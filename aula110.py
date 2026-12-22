# groupy = agrupando valores (itertools)

from itertools import groupby

def cria_aluno(nome, nota):
    return {'nome': nome, 'nota': nota}

def print_iter(iterator):
    print(*list(iterator), sep='\n')
    print()

alunos = [
    cria_aluno('Luiz', 'A'),
    cria_aluno('Letícia', 'B'),
    cria_aluno('Fabrício', 'A'),
    cria_aluno('Rosemary', 'C'),
    cria_aluno('Joana', 'D'),
    cria_aluno('João', 'A'),
    cria_aluno('Eduardo', 'B'),
    cria_aluno('André', 'A'),
    cria_aluno('Anderson', 'C')
]

print_iter(alunos)

def agruparpor(chave, lista):
    lista = sorted(lista, key=lambda item: item[chave])

    agrupamento = dict()

    for item in lista:
        grupo = item[chave]
        if grupo not in agrupamento:
            agrupamento[grupo] = []

        if item not in agrupamento[grupo]:
            agrupamento[grupo].append(item.copy())

    return tuple(agrupamento.items())


agrupamento_por_nota = agruparpor('nota', alunos)
print(agrupamento_por_nota) # quase um groupy do módulo itertools

for grupo, lista in agrupamento_por_nota:
    print(f'Alunos nota {grupo}')
    print_iter(lista)


print()

print_iter(alunos)
