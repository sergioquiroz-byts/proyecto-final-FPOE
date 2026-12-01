from rest_framework.routers import DefaultRouter
from ventas.views.productos_viewset import ProductoViewSet
from ventas.views.venta_viewset import VentaViewSet
from ventas.views.detalle_venta_viewset import DetalleVentaViewSet

router = DefaultRouter()
router.register("productos", ProductoViewSet, basename="producto")
router.register("ventas", VentaViewSet, basename="venta")
router.register("detalles", DetalleVentaViewSet, basename="detalle")

urlpatterns = router.urls
