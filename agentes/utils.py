import sqlite3
        
def hierarquia():
    dados = [('Diretor Geral', 120000), ('Diretor', 115000), ('Delegado Geral', 110000), ('Delegado', 100000), ('Inspetor Chefe', 95000), ('Inspetor I', 90000), ('Inspetor II', 85000), ('Inspetor III', 80000), ('Escrivão', 75000), ('Investigador C.E', 70000), ('Investigador I', 65000), ('Investigador II', 60000), ('Investigador III', 55000), ('Perito Criminal', 50000), ('AGT.OP', 45000), ('AGT I', 40000), ('AGT II', 35000), ('AGT III', 30000), ('Aluno', 25000)]

    conexao = sqlite3.connect('db.sqlite3')
    cursor = conexao.cursor()

    cursor.executemany("""
        insert into agentes_hierarquia (cargo, salario)
        values (?, ?)
    """, dados)
    conexao.commit()
    cursor.close()

def corporacao():
    dados = [('Policia Federal'), ('Policia Civil'), ('PMESP'), ('PMERJ'), ('BOPE'), ('Força Nacional'), ('Exercito Brasileiro'), ('GATE'), ('ROTA')]
    conexao = sqlite3.connect('db.sqlite3')
    cursor = conexao.cursor()
    cursor.executemany("""
    insert into portes_corporacao (corporacao) values (?)
""", dados)
    conexao.commit()
    cursor.close()

def formatar(a):
    numero_str = str(a)

    if len(numero_str) >= 7 and len(numero_str) <= 9:
        numero_str = f'{numero_str[0:len(numero_str)-6]}.{numero_str[-6:-3]}.{numero_str[-3:]}'
        
    elif len(numero_str) <= 6 and len(numero_str) >= 4:
        numero_str = f'{numero_str[0: len(numero_str)-3]}.{numero_str[-3:]}'  
        
    return numero_str

def calcular_total(a):
    list = []
    dicionario = {}

    total = 0
    for tot in a:
        total += tot.agente.cargo.salario
        if tot.id not in list:
            list.append(tot.id)
            dicionario[tot.id] = tot.id
            dicionario[f'rg{tot.id}'] = tot.agente.rg
            dicionario[f'nome{tot.id}'] = tot.agente.nome
            dicionario[f'cargo{tot.id}'] = tot.agente.cargo.cargo
            dicionario[f'salario{tot.id}'] = formatar(tot.agente.cargo.salario)

    return [total, dicionario]

def att_hierarquia():
    conexao = sqlite3.connect('db.sqlite3')
    cursor = conexao.cursor()

    inicial = 19
    salario = int(input('Digite o salário inicial: '))
    intervalo = int(input('Digite o intervalo: '))

    while inicial >= 1:
        cursor.execute(f"""
        UPDATE agentes_hierarquia set salario = {salario} WHERE id = {inicial}
    """)
        conexao.commit()
        salario += intervalo
        inicial -= 1
    cursor.close()
