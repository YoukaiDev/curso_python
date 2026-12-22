# lista = [4, 32, 1, 34, 5, 6, 6, 21]
# lista.sort(reverse=True)


lista = [
    {'nome': 'Luiz', 'sobrenome': 'Miranda'},
    {'nome': 'Maria', 'sobrenome': 'Oliveira'},
    {'nome': 'Daniel', 'sobrenome': 'Silva'},
    {'nome': 'Eduardo', 'sobrenome': 'Moreira'},
    {'nome': 'Aline', 'sobrenome': 'Souza'}
]

# def ordena(item):
#     return item['nome']

# lista.sort(key=ordena)

# lista.sort(key=lambda item: item['nome'])

nova_lista = sorted(lista, key=lambda item: item['nome'])

for item in nova_lista:
    print(item)