from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.messages import constants
from django.http import HttpResponse, FileResponse
from django.conf import settings
from django.template.loader import render_to_string

from .models import Hierarquia, AgenteFederal, Pagamento
from datetime import datetime
import os
from io import BytesIO
from weasyprint import HTML
from .utils import formatar, calcular_total
# Create your views here.

def home(request): #Página
    return render(request, 'home.html')

def cadastrar_hierarquia(request): #Página
    if request.method == 'POST':
        cargo = request.POST.get('cargo')
        salario = request.POST.get('salario')

        if cargo != '' and salario != '':
            hierarchy = Hierarquia(cargo=cargo, salario=salario)
            hierarchy.save()
            messages.add_message(request, constants.SUCCESS, 'Cargo cadastrado com sucesso')
        else:
            messages.add_message(request, constants.ERROR, 'Adicione um cargo e um salário')

        return redirect('cadastrar_hierarquia')
    else:
        return render(request, 'cadastrar_hierarquia.html')

def atualizar_hierarquia(request): #Página
    hierarquia = Hierarquia.objects.all()
    if request.method == 'POST':
        cargo = request.POST.get('cargo')
        salario = request.POST.get('salario')

        if cargo != '' and salario != '':
            hierarchy = Hierarquia.objects.get(id=cargo)
            hierarchy.salario = salario
            hierarchy.save()
            messages.add_message(request, constants.SUCCESS, 'Cargo cadastrado com sucesso')
        else:
            messages.add_message(request, constants.ERROR, 'Adicione um cargo e um salário')
        
        return redirect('atualizar_hierarquia')
    else:
        for e in hierarquia:
            #print(f'{e} - R$ {formatar(e.salario)},00')
            print(f'{e}')
        return render(request, 'atualizar_hierarquia.html', {'hierarquia': hierarquia})

def cadastrar_agente(request): #Página
    if request.method == 'GET':
        hierarchy = Hierarquia.objects.all()
        return render(request, 'cadastrar_agente.html', {'hierarchy': hierarchy})
    
    else:
        nome = request.POST.get('nome')
        rg = request.POST.get('rg')
        data_nascimento = request.POST.get('data_nascimento')
        cargo = request.POST.get('cargo')

        if nome != '' and rg != '' and data_nascimento != '' and cargo != '':

            agente = AgenteFederal(nome=nome, rg=rg, data_nascimento=data_nascimento, cargo=Hierarquia.objects.get(id=cargo))
            agente.save()
            messages.add_message(request, constants.SUCCESS, 'Agente cadastrado com sucesso')
        else:
            messages.add_message(request, constants.ERROR, 'Preencha todos os campos')

        return redirect('cadastrar_agente')
        
def pagamento(request): #Página
    pagar = Pagamento.objects.all()
    federais = AgenteFederal.objects.all()
    filtro = pagar.filter(status=1)

    total = 0
    pago = 0
    restante = 0


    DIA_ATUAL = datetime.now().day
    MES_ATUAL = datetime.now().month
    ANO_ATUAL = datetime.now().year
    if request.method == 'GET':
        for pag in filtro:
            pago += pag.agente.cargo.salario
            
        for tot in pagar:
            total += tot.agente.cargo.salario

        restante = total - pago

        if pago:
            pago = formatar(pago)
        if total:
            total = formatar(total)
        if restante:
            restante = formatar(restante)

        
        return render(request, 'pagamento.html', {'federais': federais, 'total': total, 'pagar': pagar, 'pago': pago, 'restante': restante, 'dia': DIA_ATUAL, 'mes':MES_ATUAL, 'ano':ANO_ATUAL})
    else:
        policial = request.POST.get('policial')
        if policial != '':

            id_policial = int(policial)
            Federal = AgenteFederal.objects.get(id=id_policial)
            valida = Pagamento.objects.filter(agente_id=Federal)

            if len(valida) != 0:
                messages.add_message(request, constants.ERROR, f'Policial já existe na tabela.')
                return redirect('pagamento')
            else:
                pagamento = Pagamento(agente=Federal, nome=Federal.nome, status=False)
                pagamento.save()
                messages.add_message(request, constants.SUCCESS, f'Policial adicionado à folha de pagamento.')
        else:
            messages.add_message(request, constants.ERROR, f'Selecione um agente.')

    return redirect('pagamento')

def gerar_pagamento(request): #Método
    DIA_ATUAL = datetime.now().day
    MES_ATUAL = datetime.now().month
    ANO_ATUAL = datetime.now().year

    planilha = Pagamento.objects.all()

    teste = calcular_total(planilha)
    
    total = teste[0]
    dicionario = teste[1]

    if total:
        total = formatar(total)

    data_atual = f'{DIA_ATUAL}/{MES_ATUAL}/{ANO_ATUAL}'
    if MES_ATUAL < 10:
        data_atual = f'{DIA_ATUAL}/0{MES_ATUAL}/{ANO_ATUAL}'
    
    path_template = os.path.join(settings.BASE_DIR, 'templates/partials/planilha.html')
    template_render = render_to_string(path_template, {'planilha': planilha, 'data_atual': data_atual, 'total': total, 'dicionario': dicionario})
    path_output = BytesIO()

    HTML(string=template_render).write_pdf(path_output)
    path_output.seek(0)

    return FileResponse(path_output, filename='planilha.pdf')

def remover(request, id): #Método
    pagar = Pagamento.objects.get(id=id)
    pagar.delete()
    return redirect('pagamento')
    
def promover(request): #Página
    agentes = AgenteFederal.objects.all()
    cargos = Hierarquia.objects.all()
    if request.method == 'GET':
        return render(request, 'promover.html', {'agentes': agentes, 'cargos': cargos})

    else:
        policial = request.POST.get('policial')
        cargo = request.POST.get('cargo')
        if policial != '' and cargo != '':
            policial = int(policial)
            cargo = int(cargo)

            agentes = AgenteFederal.objects.get(id=policial)
            cargos = Hierarquia.objects.get(id=cargo)

            if agentes.cargo_id > cargos.id:
                messages.add_message(request, constants.SUCCESS, f'{agentes.nome} foi promovido à {cargos}')
            else:
                messages.add_message(request, constants.SUCCESS, f'{agentes.nome} foi rebaixado à {cargos}')
            agentes.cargo = cargos
            agentes.save()
            return redirect('promover')

def alterar(request, agente_id): #Método
    pagar = Pagamento.objects.get(agente_id=agente_id)
    pagar.status = not pagar.status
    
    if pagar.status:
        pagar.data_pagamento = f'{datetime.now().day}/{datetime.now().month}/{datetime.now().year}'
    else:
        pagar.data_pagamento = None
    pagar.save()
    return redirect('pagamento')

def remover_agente(request): #Página
    agente = AgenteFederal.objects.all()

    if request.method == 'POST':
        id = request.POST.get('agente')
        id= int(id)
        get_agente = agente.get(id=id)

        messages.add_message(request, constants.SUCCESS, f'{get_agente.nome} foi excluído do quadro de agentes da Policia Federal')

        get_agente.delete()
        return redirect('remover_agente')
    else:
        return render(request, 'remover_agente.html', {'agente': agente,})
    