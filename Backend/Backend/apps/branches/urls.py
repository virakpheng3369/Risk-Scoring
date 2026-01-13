from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import BranchViewSet

router = SimpleRouter(trailing_slash=False)
router.register(r'', BranchViewSet, basename='branch')

urlpatterns = router.urls

