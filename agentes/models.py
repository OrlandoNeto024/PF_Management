from django.db import models
from portes.models import Porte
from datetime import datetime

# Create your models here.
class Hierarquia(models.Model):
    cargo = models.CharField(max_length=250)
    salario = models.IntegerField()

    def __str__(self):
        return self.cargo

class AgenteFederal(models.Model):
    nome = models.CharField(max_length=250)
    rg = models.CharField(max_length=10)
    data_nascimento = models.DateField()
    cargo = models.ForeignKey(Hierarquia, on_delete=models.DO_NOTHING)

    def __str__(self):
        return self.nome

class Pagamento(models.Model):
    agente = models.ForeignKey(AgenteFederal, on_delete=models.CASCADE)
    nome = models.CharField(max_length=250)
    status = models.BooleanField(default=False)
    data_pagamento = models.CharField(max_length=150, null=True)
    
    def __str__(self):
        return self.nome

