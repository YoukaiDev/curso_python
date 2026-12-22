import pprint

def p(v):
    pprint.pprint(v, sort_dicts=False, width=40)


lista = [numero for numero in range(10)]

p(lista)

print()


# Mapeamento de dados em list list comprehension
def criar_produto(nome, preco):
    return {'nome': nome, 'preco': preco}
produtos = [
    criar_produto('p1', 20),
    criar_produto('p2', 10),
    criar_produto('p3', 30)
]

p(produtos)


produtos_atualizados = [
    {**produto, 'preco': produto['preco'] - (produto['preco'] * 0.15)}
    if produto['preco'] > 20 else {**produto}
    for produto in produtos
]

p(produtos_atualizados)

print()


# Filtro com list comprehension

produtos_com_preco_maior_que_dez = [
    {**produto}

    for produto in produtos

    if produto['preco'] > 10
]

p(produtos_com_preco_maior_que_dez)