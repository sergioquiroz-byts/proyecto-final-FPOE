import re
from decimal import Decimal, InvalidOperation


class Validaciones():

    @staticmethod
    def validarTexto(valor, campo, maximo, obligatorio=True):
        texto = valor.strip()
        if obligatorio and not texto:
            return campo + ': falta este dato.'
        if len(texto) > maximo:
            return campo + ': admite máximo ' + str(maximo) + ' caracteres.'
        return None

    @staticmethod
    def validarEntero(valor, campo, minimo):
        texto = valor.strip()
        if not re.fullmatch(r'[0-9]+', texto) or int(texto) < minimo:
            return campo + ': debe ser un número entero mayor o igual a ' + str(minimo) + '.'
        return None

    @staticmethod
    def validarDecimalMayorCero(valor, campo):
        texto = valor.strip()
        try:
            numero = Decimal(texto)
            if numero <= Decimal('0'):
                raise InvalidOperation
        except InvalidOperation:
            return campo + ': debe ser un número mayor que cero.'
        return None

    @staticmethod
    def validarProducto(producto):
        errores = [
            Validaciones.validarTexto(producto.nombre.get(), 'Nombre', 100),
            Validaciones.validarDecimalMayorCero(producto.precio.get(), 'Precio'),
            Validaciones.validarEntero(producto.stock.get(), 'Stock', 0),
        ]
        return [error for error in errores if error]

    @staticmethod
    def validarVenta(venta):
        errores = [
            Validaciones.validarTexto(venta.cliente.get(), 'Cliente', 100),
        ]
        if venta.metodo_pago.get() not in venta.METODOS_PAGO:
            errores.append('Método de pago: seleccione una opción válida.')
        return [error for error in errores if error]

    @staticmethod
    def validarDetalleVenta(detalle):
        errores = []
        if not detalle.producto_texto.get().strip():
            errores.append('Producto: seleccione un producto activo.')
        err_cant = Validaciones.validarEntero(detalle.cantidad.get(), 'Cantidad', 1)
        if err_cant:
            errores.append(err_cant)
        return errores
