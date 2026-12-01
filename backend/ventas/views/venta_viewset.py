from rest_framework.viewsets import ModelViewSet
from ventas.models.venta import Venta
from ventas.serializers.venta_serializer import VentaSerializer


class VentaViewSet(ModelViewSet):
    queryset = Venta.objects.all()
    serializer_class = VentaSerializer
