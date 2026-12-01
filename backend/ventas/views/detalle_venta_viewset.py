from django.db import transaction
from rest_framework.viewsets import ModelViewSet
from ventas.models.detalles_venta import DetalleVenta
from ventas.models.producto import Producto
from ventas.serializers.detalles_venta_serializer import DetalleVentaSerializer


class DetalleVentaViewSet(ModelViewSet):
    serializer_class = DetalleVentaSerializer

    def get_queryset(self):
        queryset = DetalleVenta.objects.select_related("producto", "venta").all()
        venta_id = self.request.query_params.get("venta")
        if venta_id is not None:
            queryset = queryset.filter(venta_id=venta_id)
        return queryset

    def perform_destroy(self, instance):
        with transaction.atomic():
            producto = Producto.objects.select_for_update().get(pk=instance.producto.pk)
            producto.stock += instance.cantidad
            producto.save()
            instance.delete()
