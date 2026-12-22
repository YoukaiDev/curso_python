# Exercício - Unir listas
# Crie uma função zipper (como o zipper de roupas)
# O trabalho dessa função será unir duas
# listas na ordem.
# Use todos os valores da menor lista.
# Ex.:
# ['Salvador', 'Ubatuba', 'Belo Horizonte']
# ['BA', 'SP', 'MG', 'RJ']
# Resultado
# [('Salvador', 'BA'), ('Ubatuba', 'SP'), ('Belo Horizonte', 'MG')]


def zipper(a, b):
    intervalo = min(len(a), len(b))

    return [
        (a[i], b[i])
        for i in range(intervalo)
    ]

l1 = ['BA', 'SP', 'MG', 'RJ']
l2 = ['Salvador', 'Ubatuba', 'Belo Horizonte']

print(zipper(l1, l2))



# from itertools import zip_longest

# l1 = ['BA', 'SP', 'MG', 'RJ']
# l2 = ['Salvador', 'Ubatuba', 'Belo Horizonte']

# print(list(zip(l1, l2)))
# print(list(zip_longest(l1, l2)))