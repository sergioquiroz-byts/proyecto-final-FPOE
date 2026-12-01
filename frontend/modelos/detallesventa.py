import tkinter as tk


class DetalleVenta():

    def __init__(self, ventana_principal):
        self.id = None
        self.ventana_principal = ventana_principal
        self.producto_texto = tk.StringVar(ventana_principal)
        self.cantidad = tk.StringVar(ventana_principal, value='1')

    def limpiar(self):
        self.id = None
        self.cantidad.set('1')
