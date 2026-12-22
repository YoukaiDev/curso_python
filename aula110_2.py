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


ordena = lambda aluno: aluno['nota']

alunos_ordenados_por_nota = sorted(alunos, key=ordena)

grupos = groupby(alunos_ordenados_por_nota, key=ordena) # só funciona com lista/tupla ordenada. Vai agrupar de acordo com a chave (key=)

for chave, grupo in grupos:
    print(chave)
    print(list(grupo))