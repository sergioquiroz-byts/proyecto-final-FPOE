import tkinter as tk


class Venta():

    METODOS_PAGO = ['EFECTIVO', 'TARJETA', 'TRANSFERENCIA']

    def __init__(self, ventana_principal):
        self.id = None
        self.ventana_principal = ventana_principal
        self.fecha = tk.StringVar(ventana_principal)
        self.cliente = tk.StringVar(ventana_principal)
        self.metodo_pago = tk.StringVar(ventana_principal, value='EFECTIVO')
        self.observaciones = tk.StringVar(ventana_principal)
        self.total = tk.StringVar(ventana_principal, value='0.00')

    def cargar(self, datos):
        self.id = datos['id']
        self.fecha.set(datos.get('fecha', ''))
        self.cliente.set(datos['cliente'])
        self.metodo_pago.set(datos['metodo_pago'])
        self.observaciones.set(datos.get('observaciones', ''))
        self.total.set(str(datos.get('total', '0.00')))

    def limpiar(self):
        self.id = None
        self.fecha.set('')
        self.cliente.set('')
        self.metodo_pago.set('EFECTIVO')
        self.observaciones.set('')
        self.total.set('0.00')

    def a_diccionario(self):
        return {
            'cliente': self.cliente.get().strip(),
            'metodo_pago': self.metodo_pago.get().strip(),
            'observaciones': self.observaciones.get().strip(),
        }
