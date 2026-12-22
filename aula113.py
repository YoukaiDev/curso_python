from functools import reduce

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


def somar(acumulador, atual):
    acumulador += atual['preco']
    return acumulador

soma_do_preco_dos_produtos = round(reduce(somar, produtos, 0), 2)

print(soma_do_preco_dos_produtos)