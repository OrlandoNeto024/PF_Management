from django.urls import path
from . import views

urlpatterns = [
    path('cadastro_portes/', views.cadastro_portes, name='cadastro_portes'),
    path('verifica_portes/', views.verifica_portes, name='verifica_portes'),
    path('portes_vencidos/', views.portes_vencidos, name='portes_vencidos'),
    path('gerar_convocacao/', views.gerar_convocacao, name='gerar_convocacao'),
    path('renova_porte/', views.renova_porte, name='renova_porte'),
    path('deletar_porte/', views.deletar_porte, name='deletar_porte'),
    path('carteira/<int:id>/', views.carteira, name='carteira'),
]