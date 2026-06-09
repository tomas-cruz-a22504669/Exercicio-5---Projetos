from django.urls import path
from . import views

urlpatterns = [
    path('projetos/', views.listar_projetos, name='projetos'),
    path('investigadores/', views.listar_investigadores, name='investigadores'),
]