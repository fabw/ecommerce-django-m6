from django.urls import path
from .views import InicioView, ProductosView, AdminPanelView, registro


urlpatterns = [
    path('', InicioView.as_view(), name='inicio'),
    path('registro/', registro, name='registro'),
    path('productos/', ProductosView.as_view(), name='productos'),
    path('admin-panel/', AdminPanelView.as_view(), name='admin_panel'),
]