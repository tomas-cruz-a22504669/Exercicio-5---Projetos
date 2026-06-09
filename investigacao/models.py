from django.db import models

# Create your models here.

class Investigador(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Projeto(models.Model):
    titulo = models.CharField(max_length=200)
    resumo = models.TextField()
    data_inicio = models.DateField()
    coordenador = models.ForeignKey(Investigador, on_delete=models.CASCADE, related_name='coordena')
    equipa = models.ManyToManyField(Investigador, related_name='associado')

    def __str__(self):
        return self.titulo

class Entregavel(models.Model):
    tipo = models.CharField(max_length=50)
    data_entrega = models.DateField()
    link = models.URLField()
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name='entregaveis')

    def __str__(self):
        return f"{self.tipo} - {self.projeto.titulo}"