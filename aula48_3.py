lista_a = [1, 2, 3, 4, [5, 6, 7]]
lista_b = lista_a + [8, 9, 10]

print(lista_a)
print(lista_b)

print('\n\n')

lista_b[4][1] = 66
lista_b[0] = 11

print(lista_a)
print(lista_b)