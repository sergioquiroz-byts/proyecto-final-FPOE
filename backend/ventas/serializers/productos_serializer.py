from decimal import Decimal
from rest_framework import serializers
from ventas.models.producto import Producto


class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ["id", "nombre", "precio", "stock", "activo"]

    def validate_nombre(self, value):
        if not value.strip():
            raise serializers.ValidationError("El nombre no puede estar vacío.")
        return value.strip()

    def validate_precio(self, value):
        if value <= Decimal("0.00"):
            raise serializers.ValidationError("El precio debe ser mayor que cero.")
        return value
