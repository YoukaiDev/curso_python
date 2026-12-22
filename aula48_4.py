lista_a = [1,2,3,4]
lista_b = lista_a

lista_b[0] = 1010101

print(lista_a)
print(lista_b)

print('\n\n')

lista_c = lista_a.copy() # cópia rasa
lista_c[1] = 3918309281302

print(lista_a)
print(lista_b)
print(lista_c)