from django.db import models
from datetime import datetime
# Create your models here.

class Investigacao(models.Model):
    nome = models.CharField(max_length=150)
    rg = models.CharField(max_length=8)
    faccao = models.CharField(max_length=150)
    suspeita = models.CharField(max_length=150)
    descricao = models.TextField()
    imagens = models.ImageField(upload_to='imagens')
    link = models.CharField(max_length=250)
    data = models.DateField(default=datetime.now())

    def __str__(self):
        return self.nome