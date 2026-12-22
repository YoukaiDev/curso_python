string = 'ABCD'
lista = ['Maria', 'Helena', 1, 2, 3, 'Eduarda']
tupla = 'Python', 'é', 'legal'

# a, b, *_, c, d = lista

# print(a, c, d)

# for nome in lista:
#     print(nome)

print(*lista) # desempacotando um iterável

print(*'abcdefghijklmnopqrstuvwxyz')