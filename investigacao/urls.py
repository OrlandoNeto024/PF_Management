from django.urls import path
from . import views

urlpatterns = [
    path('registro/', views.registro, name='registro'),
    path('consultar_registros/', views.consultar_registros, name='consultar_registros'),
    path('detalhes/<int:id>/', views.detalhes, name='detalhes'),
]
