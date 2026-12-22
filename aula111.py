from functools import partial
from types import GeneratorType

# map - para mapear dados

def print_iter(iterator):
    print(*list(iterator), sep='\n')
    print()


cria_produto = lambda nome,preco: {'nome': nome, 'preco': preco}

produtos = [
    cria_produto('Produto 5', 10.00),
    cria_produto('Produto 1', 22.32),
    cria_produto('Produto 3', 10.11),
    cria_produto('Produto 2', 105.87),
    cria_produto('Produto 4', 69.90)
]

print_iter(produtos)

print()

def aumentar_porcentagem(valor, porcentagem):
    return  round(valor * porcentagem, 2)

aumentar_dez_porcento = partial(
    aumentar_porcentagem,
    porcentagem=1.1
)

def mudar_preco_de_produto(produto):
    return {
        **produto,
        'preco': aumentar_dez_porcento(produto['preco'])
    }

novos_produtos = list(map(
    mudar_preco_de_produto,
    produtos
))

print(novos_produtos)
print(hasattr(novos_produtos, '__iter__'))
print(hasattr(novos_produtos, '__next__'))
print(isinstance(novos_produtos, map))
print(isinstance(novos_produtos, GeneratorType))

print()

print_iter(novos_produtos)
print_iter(novos_produtos)
print_iter(novos_produtos)

