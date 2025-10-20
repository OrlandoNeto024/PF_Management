from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('cadastrar_hierarquia/', views.cadastrar_hierarquia, name='cadastrar_hierarquia'),
    path('atualizar_hierarquia/', views.atualizar_hierarquia, name='atualizar_hierarquia'),
    path('cadastrar_agente/', views.cadastrar_agente, name='cadastrar_agente'),
    path('pagamento/', views.pagamento, name='pagamento'),
    path('remover/<int:id>/', views.remover, name='remover'),
    path('promover/', views.promover, name='promover'),
    path('alterar/<int:agente_id>/', views.alterar, name='alterar'),
    path('gerar_pagamento/', views.gerar_pagamento, name='gerar_pagamento'),
    path('remover_agente/', views.remover_agente, name='remover_agente')
]