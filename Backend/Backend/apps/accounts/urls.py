from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import login, logout, current_user

urlpatterns = [
    path('login/', login, name='login'),
    path('logout/', logout, name='logout'),
    path('refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('user/', current_user, name='current-user'),
]

