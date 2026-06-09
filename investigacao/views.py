from django.shortcuts import render

# Create your views here.
from .models import Projeto, Investigador

def listar_projetos(request):
    projetos = Projeto.objects.select_related('coordenador').prefetch_related('equipa', 'entregaveis')
    return render(request, 'projetos.html', {'projetos': projetos})

def listar_investigadores(request):
    investigadores = Investigador.objects.prefetch_related('coordena', 'associado')
    return render(request, 'investigadores.html', {'investigadores': investigadores})