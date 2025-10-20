from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.messages import constants

from .models import Investigacao

# Create your views here.

def registro(request): #Página
    if request.method == 'POST':
        nome = request.POST.get('nome')
        rg = request.POST.get('rg')
        faccao = request.POST.get('faccao')
        suspeita = request.POST.get('suspeita')
        descricao = request.POST.get('descricao')
        imagens = request.FILES.get('imagens')
        link = request.POST.get('link')

        if nome == '':
            nome = 'S/Nome'
        if rg == '':
            rg = 'S/RG'
        if faccao == '':
            faccao = 'S/Fac'
        if link == '':
            link = 'S/Link'
            
        inv = Investigacao(nome=nome, rg=rg, faccao=faccao, suspeita=suspeita, descricao=descricao, imagens=imagens, link=link)
        inv.save()

        messages.add_message(request, constants.SUCCESS, 'Registro atualizado com sucesso.')

        return redirect('registro')
    else:
        return render(request, 'registro.html')
    
def consultar_registros(request): #Página
    inv = Investigacao.objects.all()
    return render(request, 'consultar_registros.html', {'inv':inv,})

def detalhes(request, id): #Página
    detalhe = Investigacao.objects.get(id=id)
    return render(request, 'detalhes.html', {'detalhe':detalhe,})

