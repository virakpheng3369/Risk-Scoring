from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import DepositViewSet

router = SimpleRouter(trailing_slash=False)
router.register(r'', DepositViewSet, basename='deposit')

urlpatterns = router.urls

