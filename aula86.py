produto = {
    'nome': 'Caneta Azul',
    'preco': 2.5,
    'categoria': 'Escritório'
}


novo_produto = {
    chave: valor
    if chave != 'preco' else valor - (valor * 0.15)
    for chave, valor in produto.items()
}


print(novo_produto)

print()

set_1 = {i for i in range(10)}

print(set_1)