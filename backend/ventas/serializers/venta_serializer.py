from decimal import Decimal
from rest_framework import serializers
from ventas.models.venta import Venta


class VentaSerializer(serializers.ModelSerializer):
    total = serializers.SerializerMethodField()

    class Meta:
        model = Venta
        fields = ["id", "fecha", "cliente", "metodo_pago", "observaciones", "total"]
        read_only_fields = ["fecha", "total"]

    def validate_cliente(self, value):
        if not value.strip():
            raise serializers.ValidationError("El nombre del cliente es obligatorio.")
        return value.strip()

    def get_total(self, obj):
        suma = sum(
            (detalle.cantidad * detalle.precio_unitario for detalle in obj.detalles.all()),
            Decimal("0.00"),
        )
        return f"{suma:.2f}"
