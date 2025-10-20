from django.db import models
from datetime import datetime
# Create your models here.

class Corporacao(models.Model):
    corporacao = models.CharField(max_length=150)
    def __str__(self):
        return self.corporacao

class Categoria(models.Model):
    categoria = models.CharField(max_length=100)
    def __str__(self):
        return self.categoria
    
class Porte(models.Model):
    nome = models.CharField(max_length=150)
    rg = models.CharField(max_length=10)
    data_nascimento = models.DateField()
    corporacao = models.ForeignKey(Corporacao, on_delete=models.DO_NOTHING)
    categoria = models.ForeignKey(Categoria, on_delete=models.DO_NOTHING)
    foto = models.ImageField(upload_to='fotos')
    expedicao = models.DateField(default=datetime.now())

    def __str__(self):
        return self.nome