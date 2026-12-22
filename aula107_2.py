# def soma_listas(a, b):
#     intervalo = min(len(a), len(b))

#     return [
#         a[i] + b[i]
#         for i in range(intervalo)
#     ]


# def soma_listas_maior(a, b):
#     menor = a if len(a) <= len(b) else b
#     maior = a if len(a) > len(b) else b

#     resultado = []

#     for i in range(len(menor)):
#         resultado.append(maior[i] + menor[i])

#     for i in range(len(menor), len(maior)):
#         resultado.append(maior[i])

#     return resultado



# lista_a = [1, 2, 3, 4, 5, 6, 7]
# lista_b = [1, 2, 3, 4]


# lista_soma_menor = soma_listas(lista_b, lista_a)

# print(lista_soma_menor)


# lista_soma_maior = soma_listas_maior(lista_a, lista_b)

# print(lista_soma_maior)


from itertools import zip_longest

lista_a = [1, 2, 3, 4, 5, 6, 7]
lista_b = [1, 2, 3, 4]

lista_soma_menor = [
    x + y
    for x, y in zip(lista_a, lista_b)
]


lista_soma_maior = [
    x + (y if y is not None else 0)
    for x, y in zip_longest(lista_a, lista_b)
]


print(lista_soma_menor)
print(lista_soma_maior)