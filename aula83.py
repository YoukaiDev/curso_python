a, b = 1, 2
a, b = b, a

print(a, b)

print()

pessoa = {
    'nome': 'Irineu',
    'sobrenome': 'dos Santos'
}

a, b = pessoa # pega as chaves, pois, por padrão, retornam-se as chaves quando um dicionário é iterado

print(a, b)

print()

nome, sobrenome = pessoa.values()
print(nome, sobrenome)


print()


chave_valor1, chave_valor2 = pessoa.items()
print(chave_valor1, chave_valor2)


print()

# Desempacotamente interno

(chave_1, valor_1), (chave_2, valor_2) = pessoa.items()
print(f'{chave_1} = {valor_1}')
print(f'{chave_2} = {valor_2}')