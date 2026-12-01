from django.db import transaction
from rest_framework import serializers
from ventas.models.detalles_venta import DetalleVenta
from ventas.models.producto import Producto


class DetalleVentaSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.ReadOnlyField(source="producto.nombre")

    class Meta:
        model = DetalleVenta
        fields = ["id", "venta", "producto", "producto_nombre", "cantidad", "precio_unitario"]
        read_only_fields = ["precio_unitario"]

    def validate(self, attrs):
        producto = attrs["producto"]
        cantidad = attrs["cantidad"]

        if not producto.activo:
            raise serializers.ValidationError("No se puede vender un producto inactivo.")
        if cantidad <= 0:
            raise serializers.ValidationError("La cantidad debe ser mayor que cero.")
        if cantidad > producto.stock:
            raise serializers.ValidationError(
                f"Stock insuficiente para '{producto.nombre}'. Disponible: {producto.stock}."
            )
        return attrs

    def create(self, validated_data):
        with transaction.atomic():
            producto = Producto.objects.select_for_update().get(pk=validated_data["producto"].pk)
            cantidad = validated_data["cantidad"]

            if cantidad > producto.stock:
                raise serializers.ValidationError(
                    f"Stock insuficiente. Disponible: {producto.stock}."
                )

            validated_data["precio_unitario"] = producto.precio
            producto.stock -= cantidad
            producto.save()
            return super().create(validated_data)
