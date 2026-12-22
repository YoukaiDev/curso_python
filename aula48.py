lista = list() # lista vazia

print(lista)
print(type(lista)) # objeto do tipo 'list'
print(bool(lista)) # False

print()

lista.append('Casa')
print(lista)
print(bool(lista)) # True


print()
lista.append('Carro')
lista.append('TV')
lista.append('Sofá')
lista.append('TV')
print(lista)

print()

del lista[1] # remove um item na posição especificada
print(lista)

print()

print(lista.remove('TV')) # remove a primeira ocorrência do argumento passado
print(lista)


print()

print(lista.insert(1, 'Teste'))
print(lista)