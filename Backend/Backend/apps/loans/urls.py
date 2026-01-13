from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import LoanViewSet

router = SimpleRouter(trailing_slash=False)
router.register(r'', LoanViewSet, basename='loan')

urlpatterns = router.urls

