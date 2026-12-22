pessoa = {
    'nome': 'Irineu',
    'sobrenome': 'Souza'
}

dados_pessoa = {
    'idade': 19,
    'altura': 1.7
}

print(pessoa, dados_pessoa)

print()


# Desempacotando dicionários em outro dicionário

pessoa_completa = {
    **pessoa,
    **dados_pessoa,
    'peso_kg': '80',
    'sobrenome': 'da Silva'
}

print(pessoa_completa)
