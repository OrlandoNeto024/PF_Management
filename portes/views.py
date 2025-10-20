from django.shortcuts import render, redirect
from django.http import HttpResponse, FileResponse
from .models import Porte, Corporacao, Categoria
from agentes.models import AgenteFederal

from django.contrib import messages
from django.contrib.messages import constants
from django.template.loader import render_to_string
from django.conf import settings

import os
from datetime import datetime
from io import BytesIO
from weasyprint import HTML

# Create your views here.

def cadastro_portes(request): #Página
    corp = Corporacao.objects.all()
    category = Categoria.objects.all()
    
    if request.method == 'POST':
        nome = request.POST.get('nome')
        nome = nome.upper()
        rg = request.POST.get('rg')
        data_nascimento = request.POST.get('data-nascimento')
        corporacao = int(request.POST.get('corporacao'))
        categoria = int(request.POST.get('categoria'))
        foto = request.FILES.get('foto')
        
        porte = Porte(nome=nome, rg=rg, data_nascimento=data_nascimento, corporacao=Corporacao.objects.get(id=corporacao), categoria=Categoria.objects.get(id=categoria),foto=foto)
        porte.save()

        messages.add_message(request, constants.SUCCESS, 'Cadastro realizado com sucesso')

        return redirect('cadastro_portes')
    
    else:
        return render(request, 'cadastro_portes.html', {'corp': corp, 'category': category})

def verifica_portes(request): #Página
    portes = Porte.objects.all()
    corp = Corporacao.objects.all()
    category = Categoria.objects.all()
    all_portes = ''
    pesquisa_corporacao = ''
    pesquisa_categoria = ''
    pesquisa_rg = ''
    lista = []
    dicionario = {}

    all_portes = portes
    for corporacao in corp:
        for x in all_portes:
            if corporacao.id == x.corporacao_id and corporacao.id not in lista:
                lista.append(corporacao.id)
                lista.append(corporacao.corporacao)
                dicionario[corporacao.id] = corporacao.corporacao

    if request.method == 'POST':
        corporacao = request.POST.get('corporacao')
        categoria = request.POST.get('categoria')
        rg = request.POST.get('rg')
        all_portes = request.POST.get('all_portes')
        if corporacao != '':
            pesquisa_corporacao = portes.filter(corporacao_id=int(corporacao))
        elif categoria != '':
            pesquisa_categoria = portes.filter(categoria_id=int(categoria))
        elif rg !='':
            pesquisa_rg = portes.filter(rg=rg)
        elif all_portes != '':
            all_portes = portes      
    
        return render(request, 'verifica_portes.html', {'all_portes': all_portes, 'pesquisa_corporacao': pesquisa_corporacao, 'pesquisa_categoria': pesquisa_categoria, 'pesquisa_rg': pesquisa_rg, 'corp': corp, 'category': category, 'dicionario': dicionario})
    
    else:     
        return render(request, 'verifica_portes.html', {'portes':portes, 'corp': corp, 'category': category, 'all_portes': all_portes, 'dicionario': dicionario})

def carteira(request, id):
    ANO_ATUAL = datetime.now().year
    
    carteira_url = os.path.join(settings.BASE_DIR, 'templates/partials/porte.html')
    porte = Porte.objects.get(id=id)

    dia = porte.expedicao.day
    mes = porte.expedicao.month
    mes_de_vencimento = mes
    
    if dia < 10:
        dia = f'0{dia}'
    
    if mes < 10:
        mes_de_vencimento = mes + 1
        if mes_de_vencimento < 10:
            mes_de_vencimento = f'0{mes_de_vencimento}'
        mes = f'0{mes}'

    idade = ANO_ATUAL - porte.data_nascimento.year

    data_expedicao = f'{dia}/{mes}/{porte.expedicao.year}'
    data_vencimento = f'{dia}/{mes_de_vencimento}/{porte.expedicao.year}'

    if porte.corporacao.id == 1:
        data_vencimento = '-'
    
    return render(request, carteira_url, {'porte': porte, 'idade': idade, 'data_expedicao': data_expedicao , 'data_vencimento': data_vencimento, 'dia': dia, 'mes': mes, })
    
def portes_vencidos(request): #Página
    ANO_ATUAL = datetime.now().year
    DIA_ATUAL = datetime.now().day
    MES_ATUAL = datetime.now().month
    portes = Porte.objects.all()
    vencidos = ''
    proximos_vencimento = ''

    if request.method == 'GET':
        return render(request, 'portes_vencidos.html')
    
    else:
        vencidos = request.POST.get('vencidos')
        vencidos_ano = ''
        vencidos_mes = ''
        proximos_vencimento = request.POST.get('proximos_vencimento')

        if vencidos:
            if portes.filter(expedicao__year__lt=ANO_ATUAL):
                vencidos_ano = portes.filter(expedicao__year__lt=ANO_ATUAL)

            if portes.filter(expedicao__month__lte=MES_ATUAL):
                vencidos_mes = portes.filter(expedicao__month__lt=MES_ATUAL).exclude(expedicao__month=MES_ATUAL-1, expedicao__day__gte=DIA_ATUAL)

        elif proximos_vencimento != '':
            proximos_vencimento = portes.filter(expedicao__month=MES_ATUAL-1).filter(expedicao__day__lte=DIA_ATUAL+5, expedicao__day__gte=DIA_ATUAL).exclude(id__in=vencidos_ano).exclude(id__in=vencidos_mes)

        return render(request, 'portes_vencidos.html', {'vencidos_ano': vencidos_ano, 'vencidos_mes':vencidos_mes ,'proximos_vencimento': proximos_vencimento})

def gerar_convocacao(request): #Método
    ANO_ATUAL = datetime.now().year
    DIA_ATUAL = datetime.now().day
    MES_ATUAL = datetime.now().month
    
    portes = Porte.objects.all()

    data_atual = f'{DIA_ATUAL}/{MES_ATUAL}/{ANO_ATUAL}'
    if MES_ATUAL < 10:
        data_atual = f'{DIA_ATUAL}/0{MES_ATUAL}/{ANO_ATUAL}'
            
    vencidos_ano = portes.filter(expedicao__year__lt=ANO_ATUAL)
    vencidos_mes = portes.filter(expedicao__month__lt=MES_ATUAL).exclude(expedicao__month=MES_ATUAL-1, expedicao__day__gte=DIA_ATUAL)

    proximos_vencimento = portes.filter(expedicao__month=MES_ATUAL-1).filter(expedicao__day__lte=DIA_ATUAL+5, expedicao__day__gte=DIA_ATUAL).exclude(id__in=vencidos_ano).exclude(id__in=vencidos_mes)

    path_template = os.path.join(settings.BASE_DIR, 'templates/partials/vencidos.html')
    template_render = render_to_string(path_template, {'vencidos_ano': vencidos_ano, 'vencidos_mes':vencidos_mes, 'data_atual': data_atual, 'proximos_vencimento': proximos_vencimento})

    path_output = BytesIO()
    
    HTML(string=template_render).write_pdf(path_output)
    path_output.seek(0)

    return FileResponse(path_output, filename='vencidos.pdf')

def renova_porte(request): #Página
    if request.method == 'GET':
        all = Porte.objects.all()
        return render(request, 'renova.html', {'all': all})
    else:
        rg = request.POST.get('rg')
        if rg != '':
            portes = Porte.objects.get(rg=rg)
            portes.expedicao = datetime.now()
            portes.save()
            messages.add_message(request, constants.SUCCESS, f'Porte de {portes.nome} renovado com sucesso')
        else:
            messages.add_message(request, constants.ERROR, 'RG inválido')
        return redirect('renova_porte')
    
def deletar_porte(request): #Página
    porte = Porte.objects.all()
    if request.method == 'POST':
        id = request.POST.get('porte_existente')
        id = int(id)
        get_porte = porte.get(id=id)
        messages.add_message(request, constants.SUCCESS, f'{get_porte.nome} foi excluído do quadro de portes.')
        get_porte.delete()
        return redirect('deletar_porte')
    else:
        return render(request, 'deletar_porte.html', {'porte': porte,})
