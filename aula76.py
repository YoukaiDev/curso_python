pessoa = {
    'nome': 'Irineu',
    'nome': 'Josué',
    'sobrenome': 'Silva',
    'idade': 25,
    'endereco': {
        'rua': 'Rua A',
        'bairro': 'Miranda',
        'numero': 181
    }
}

# pessoa = dict(nome='Marco', sobrenome='Santos')

print(pessoa)
# print(pessoa['endereco']['rua'])

for chave in pessoa:
    print(f'{chave} = {pessoa[chave]}')

del pessoa['endereco']

print(pessoa)

pessoa['hobbies'] = ['anime', 'mangá', 'dorama', 'livro']

print(pessoa)

print(pessoa.get('nome', None)) # se a chave 'nome' existir, será retornado o valor; caso contrário, será retornado None
print(pessoa.get('matricula', None)) # se a chave 'matricula' existir, será retornado o valor; caso contrário, será retornado None