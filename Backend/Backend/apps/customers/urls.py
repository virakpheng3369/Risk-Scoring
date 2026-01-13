from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import CustomerViewSet, RiskScoreViewSet

router = SimpleRouter(trailing_slash=False)
router.register(r'', CustomerViewSet, basename='customer')
router.register(r'risk-scores', RiskScoreViewSet, basename='riskscore')

urlpatterns = router.urls

