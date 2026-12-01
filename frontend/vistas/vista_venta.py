from tkinter import messagebox, ttk
from controladores.comunicacion import ErrorComunicacion
from controladores.validaciones import Validaciones
from modelos.detallesventa import DetalleVenta
from modelos.venta import Venta
from vistas.vista_base import VistaBase


class VistaVenta(VistaBase):

    titulo_formulario = 'Registro de Venta'
    recurso = 'ventas'
    columnas = (
        ('id', 'ID', 45),
        ('cliente', 'Cliente', 180),
        ('metodo_pago', 'Pago', 115),
        ('total', 'Total ($)', 95),
        ('fecha', 'Fecha', 140),
    )

    def __init__(self, contenedor, comunicacion):
        self.modelo_detalle = DetalleVenta(contenedor)
        self.mapa_productos_combo = {}
        self.detalles_actuales = {}
        super().__init__(contenedor, comunicacion)
        self._construir_panel_detalles()

    def crear_modelo(self):
        return Venta(self)

    def construir_campos(self, marco):
        marco.columnconfigure(1, weight=2)
        marco.columnconfigure(3, weight=1)
        marco.columnconfigure(5, weight=2)

        entry_cliente = ttk.Entry(marco, textvariable=self.modelo.cliente)
        combo_pago = ttk.Combobox(
            marco,
            textvariable=self.modelo.metodo_pago,
            values=Venta.METODOS_PAGO,
            state='readonly',
        )
        entry_obs = ttk.Entry(marco, textvariable=self.modelo.observaciones)

        ttk.Label(marco, text='Cliente').grid(row=0, column=0, sticky='w', pady=4, padx=(0, 8))
        entry_cliente.grid(row=0, column=1, sticky='ew', pady=4, padx=(0, 16))

        ttk.Label(marco, text='Método de pago').grid(row=0, column=2, sticky='w', pady=4, padx=(0, 8))
        combo_pago.grid(row=0, column=3, sticky='ew', pady=4, padx=(0, 16))

        ttk.Label(marco, text='Observaciones').grid(row=0, column=4, sticky='w', pady=4, padx=(0, 8))
        entry_obs.grid(row=0, column=5, sticky='ew', pady=4)

    def _construir_panel_detalles(self):
        marco_det = ttk.LabelFrame(self, text='Productos de la Venta Seleccionada', padding=10)
        marco_det.grid(row=4, column=0, sticky='nsew', pady=(10, 0))
        marco_det.columnconfigure(1, weight=1)
        self.rowconfigure(4, weight=1)

        ttk.Label(marco_det, text='Producto activo').grid(row=0, column=0, sticky='w', padx=(0, 8), pady=4)
        self.combo_productos = ttk.Combobox(
            marco_det,
            textvariable=self.modelo_detalle.producto_texto,
            state='readonly',
        )
        self.combo_productos.grid(row=0, column=1, sticky='ew', padx=(0, 12), pady=4)

        ttk.Label(marco_det, text='Cantidad').grid(row=0, column=2, sticky='w', padx=(0, 8), pady=4)
        entry_cant = ttk.Entry(marco_det, textvariable=self.modelo_detalle.cantidad, width=8)
        entry_cant.grid(row=0, column=3, sticky='w', padx=(0, 12), pady=4)

        self.boton_agregar_det = ttk.Button(
            marco_det,
            text='Agregar producto',
            command=self.accion_agregar_detalle,
            state='disabled',
        )
        self.boton_agregar_det.grid(row=0, column=4, padx=(0, 6), pady=4)

        self.boton_quitar_det = ttk.Button(
            marco_det,
            text='Quitar seleccionado',
            command=self.accion_eliminar_detalle,
            state='disabled',
        )
        self.boton_quitar_det.grid(row=0, column=5, pady=4)

        cols_det = (
            ('id', 'ID', 45),
            ('producto_nombre', 'Producto', 250),
            ('cantidad', 'Cantidad', 80),
            ('precio_unitario', 'Precio Unit. ($)', 110),
            ('subtotal', 'Subtotal ($)', 110),
        )
        claves = [c[0] for c in cols_det]
        self.tabla_detalles = ttk.Treeview(marco_det, columns=claves, show='headings', height=5, selectmode='browse')
        for clave, titulo, ancho in cols_det:
            self.tabla_detalles.heading(clave, text=titulo, anchor='w')
            self.tabla_detalles.column(clave, width=ancho, anchor='w')

        self.tabla_detalles.grid(row=1, column=0, columnspan=6, sticky='nsew', pady=(6, 4))
        marco_det.rowconfigure(1, weight=1)
        self.tabla_detalles.bind('<<TreeviewSelect>>', self.al_seleccionar_detalle)

        self.etiqueta_total = ttk.Label(
            marco_det,
            text='TOTAL DE LA VENTA: $0.00',
            font=('TkDefaultFont', 10, 'bold'),
        )
        self.etiqueta_total.grid(row=2, column=0, columnspan=6, sticky='e', pady=(4, 0))

    def refrescar(self, mensaje=''):
        super().refrescar(mensaje)
        self.cargar_productos_activos()
        if self.modelo.id is not None:
            self.cargar_detalles_venta(self.modelo.id)
        else:
            self.limpiar_tabla_detalles()

    def cargar_productos_activos(self):
        try:
            productos = self.comunicacion.listar('productos')
        except ErrorComunicacion:
            return

        self.mapa_productos_combo = {}
        opciones = []
        for p in productos:
            if p.get('activo'):
                texto = f"{p['id']} - {p['nombre']} (${p['precio']} | Stock: {p['stock']})"
                opciones.append(texto)
                self.mapa_productos_combo[texto] = p['id']

        self.combo_productos['values'] = opciones
        if opciones and self.modelo_detalle.producto_texto.get() not in self.mapa_productos_combo:
            self.combo_productos.current(0)
        elif not opciones:
            self.combo_productos.set('')

    def al_seleccionar(self, evento):
        super().al_seleccionar(evento)
        if self.modelo.id is not None:
            self.boton_agregar_det.state(['!disabled'])
            self.cargar_detalles_venta(self.modelo.id)
            self.etiqueta_total.config(text=f"TOTAL DE LA VENTA: ${self.modelo.total.get()}")

    def accion_limpiar(self):
        super().accion_limpiar()
        self.limpiar_tabla_detalles()

    def limpiar_tabla_detalles(self):
        if hasattr(self, 'tabla_detalles'):
            self.tabla_detalles.delete(*self.tabla_detalles.get_children())
            self.detalles_actuales = {}
            self.boton_agregar_det.state(['disabled'])
            self.boton_quitar_det.state(['disabled'])
            self.etiqueta_total.config(text='TOTAL DE LA VENTA: $0.00')

    def cargar_detalles_venta(self, venta_id):
        try:
            detalles = self.comunicacion.listar('detalles', filtros={'venta': venta_id})
        except ErrorComunicacion as error:
            messagebox.showerror('No se pudo consultar detalles', str(error))
            return

        self.tabla_detalles.delete(*self.tabla_detalles.get_children())
        self.detalles_actuales = {d['id']: d for d in detalles}
        for d in detalles:
            subtotal = float(d['cantidad']) * float(d['precio_unitario'])
            self.tabla_detalles.insert(
                '',
                'end',
                iid=str(d['id']),
                values=(d['id'], d['producto_nombre'], d['cantidad'], d['precio_unitario'], f'{subtotal:.2f}'),
            )
        self.boton_quitar_det.state(['disabled'])
        registro_venta = self.registros.get(venta_id)
        if registro_venta:
            self.etiqueta_total.config(text=f"TOTAL DE LA VENTA: ${registro_venta.get('total', '0.00')}")

    def al_seleccionar_detalle(self, evento):
        seleccion = self.tabla_detalles.selection()
        self.boton_quitar_det.state(['!disabled'] if seleccion else ['disabled'])

    def accion_agregar_detalle(self):
        if self.modelo.id is None:
            messagebox.showwarning('Selección', 'Seleccione primero una venta en la tabla superior.')
            return

        errores = Validaciones.validarDetalleVenta(self.modelo_detalle)
        if errores:
            messagebox.showwarning('Revise los datos', '\n'.join(errores))
            return

        texto_prod = self.modelo_detalle.producto_texto.get()
        producto_id = self.mapa_productos_combo.get(texto_prod)
        if producto_id is None:
            messagebox.showwarning('Producto', 'Seleccione un producto activo válido.')
            return

        datos = {
            'venta': self.modelo.id,
            'producto': producto_id,
            'cantidad': int(self.modelo_detalle.cantidad.get().strip()),
        }
        try:
            self.comunicacion.crear('detalles', datos)
        except ErrorComunicacion as error:
            messagebox.showerror('No se pudo agregar el producto', str(error))
            return

        self.modelo_detalle.limpiar()
        self.refrescar('Producto agregado a la venta.')

    def accion_eliminar_detalle(self):
        seleccion = self.tabla_detalles.selection()
        if not seleccion:
            return
        detalle_id = int(seleccion[0])
        try:
            self.comunicacion.eliminar('detalles', detalle_id)
        except ErrorComunicacion as error:
            messagebox.showerror('No se pudo quitar el producto', str(error))
            return

        self.refrescar('Producto quitado de la venta.')

    def validar(self):
        return Validaciones.validarVenta(self.modelo)

    def datos_formulario(self):
        return self.modelo.a_diccionario()

    def valores_fila(self, registro):
        fecha = str(registro.get('fecha', ''))[:16].replace('T', ' ')
        return (
            registro.get('id', ''),
            registro.get('cliente', ''),
            registro.get('metodo_pago', ''),
            registro.get('total', '0.00'),
            fecha,
        )

    def texto_confirmar_eliminar(self, registro):
        return f"¿Eliminar la venta #{registro.get('id', '')} de {registro.get('cliente', '')}?"
