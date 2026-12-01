from tkinter import messagebox, ttk
from controladores.comunicacion import ErrorComunicacion
from controladores.validaciones import Validaciones
from modelos.productos import Producto
from vistas.vista_base import VistaBase


class VistaProducto(VistaBase):

    titulo_formulario = 'Datos del Producto'
    recurso = 'productos'
    columnas = (
        ('id', 'ID', 50),
        ('nombre', 'Nombre del Producto', 280),
        ('precio', 'Precio ($)', 120),
        ('stock', 'Stock', 100),
        ('activo', 'Estado', 120),
    )

    def crear_modelo(self):
        return Producto(self)

    def construir_campos(self, marco):
        marco.columnconfigure(1, weight=2)
        marco.columnconfigure(3, weight=1)
        marco.columnconfigure(5, weight=1)

        entry_nombre = ttk.Entry(marco, textvariable=self.modelo.nombre)
        entry_precio = ttk.Entry(marco, textvariable=self.modelo.precio)
        entry_stock = ttk.Entry(marco, textvariable=self.modelo.stock)

        ttk.Label(marco, text='Nombre').grid(row=0, column=0, sticky='w', pady=4, padx=(0, 8))
        entry_nombre.grid(row=0, column=1, sticky='ew', pady=4, padx=(0, 16))

        ttk.Label(marco, text='Precio ($)').grid(row=0, column=2, sticky='w', pady=4, padx=(0, 8))
        entry_precio.grid(row=0, column=3, sticky='ew', pady=4, padx=(0, 16))

        ttk.Label(marco, text='Stock').grid(row=0, column=4, sticky='w', pady=4, padx=(0, 8))
        entry_stock.grid(row=0, column=5, sticky='ew', pady=4)

    def crear_botones(self):
        super().crear_botones()
        self.boton_estado = ttk.Button(
            self.boton_limpiar.master,
            text='Desactivar',
            command=self.accion_cambiar_estado,
            state='disabled'
        )
        self.boton_estado.pack(side='left', padx=(24, 0))

    def actualizar_botones(self):
        super().actualizar_botones()
        registro = self.registros.get(self.modelo.id)
        if registro is None:
            self.boton_estado.state(['disabled'])
        else:
            self.boton_estado.state(['!disabled'])
            self.boton_estado.config(text='Desactivar' if registro.get('activo') else 'Activar')

    def accion_cambiar_estado(self):
        registro = self.registros[self.modelo.id]
        cambio = {'activo': not registro.get('activo', True)}
        try:
            self.comunicacion.modificar(self.recurso, registro['id'], cambio)
        except ErrorComunicacion as error:
            messagebox.showerror('No se pudo cambiar el estado', str(error))
            return
        self.refrescar('Producto activado.' if cambio['activo'] else 'Producto desactivado.')

    def validar(self):
        return Validaciones.validarProducto(self.modelo)

    def datos_formulario(self):
        return self.modelo.a_diccionario()

    def valores_fila(self, registro):
        return (
            registro.get('id', ''),
            registro.get('nombre', ''),
            registro.get('precio', ''),
            registro.get('stock', ''),
            'Activo' if registro.get('activo') else 'Inactivo',
        )

    def texto_confirmar_eliminar(self, registro):
        return f"¿Eliminar el producto '{registro.get('nombre', '')}'?"
