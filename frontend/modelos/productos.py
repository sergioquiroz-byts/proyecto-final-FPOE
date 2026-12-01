import tkinter as tk


class Producto():

    def __init__(self, ventana_principal):
        self.id = None
        self.ventana_principal = ventana_principal
        self.nombre = tk.StringVar(ventana_principal)
        self.precio = tk.StringVar(ventana_principal)
        self.stock = tk.StringVar(ventana_principal, value='0')
        self.activo = tk.BooleanVar(ventana_principal, value=True)

    def cargar(self, datos):
        self.id = datos['id']
        self.nombre.set(datos['nombre'])
        self.precio.set(str(datos['precio']))
        self.stock.set(str(datos['stock']))
        self.activo.set(bool(datos['activo']))

    def limpiar(self):
        self.id = None
        self.nombre.set('')
        self.precio.set('')
        self.stock.set('0')
        self.activo.set(True)

    def a_diccionario(self):
        return {
            'nombre': self.nombre.get().strip(),
            'precio': f"{float(self.precio.get().strip()):.2f}",
            'stock': int(self.stock.get().strip()),
            'activo': bool(self.activo.get()),
        }
