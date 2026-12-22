lista_a = [1, 2, 3, 4, 5]
lista_b = [6, 7, 8, 9, 10]
lista_c = lista_a + lista_b
lista_c.extend([11, 12, 13, 14, 15])

lista_a[0] = 0

print(lista_a)
print(lista_b)
print(lista_c)