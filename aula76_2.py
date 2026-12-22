pessoa = {
    'nome': 'Josué',
    'sobrenome': 'da Silva'
}

print(pessoa.__len__()) # retorna a quantidade de chaves que o dicionário tem
print(len(pessoa)) # chama, internamente, __len__() do dicionário

print()

print(pessoa.keys()) # retorna um objeto, do tipo dict_keys, contendo as chaves do dicionário
print(tuple(pessoa.keys())[0]) # converta para uma lista ou tupla para poder acessar os valores

print()

for chave in pessoa: # ou for chave in pessoa.keys(). É a mesma coisa!
    print(chave)

print()

print(pessoa.values()) # retorna um objeto, do tipo dict_values, contendo os valores das chaves
print(tuple(pessoa.values())[0])

print()

for valor in pessoa.values():
    print(valor)


print()

print(pessoa.items()) # retorna um objeto, do tipo dict_items, contendo os pares chave e valor
print(tuple(pessoa.items()))

print()


for chave, valor in pessoa.items():
    print(f'{chave} = {valor}')


print()

pessoa.setdefault('idade', 18) # caso o dicionário tenha a chave 'idade', será retornado o valor dessa chave; caso contrário, será criada uma chave 'idade' com o valor 18

print(pessoa['idade'])