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


novos_produtos = filter(lambda p: p['preco'] > 20, produtos)

print(isinstance(novos_produtos, filter))
print(hasattr(novos_produtos, '__iter__')) # é iterável, pois retorna um iterador
print(hasattr(novos_produtos, '__next__')) # é um iterador, pois tem __next__

novos_produtos = list(novos_produtos)
print(novos_produtos)

print_iter(novos_produtos)