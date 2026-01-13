"""
URL configuration for banking_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

# Customize admin site
admin.site.site_header = 'Banking Analytics Dashboard - Admin'
admin.site.site_title = 'Banking Admin'
admin.site.index_title = 'Welcome to Banking Analytics Administration'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.accounts.urls')),
    path('api/branches/', include('apps.branches.urls')),
    path('api/customers/', include('apps.customers.urls')),
    path('api/deposits/', include('apps.deposits.urls')),
    path('api/loans/', include('apps.loans.urls')),
    path('api/transactions/', include('apps.transactions.urls')),
    path('api/analytics/', include('apps.analytics.urls')),
]
