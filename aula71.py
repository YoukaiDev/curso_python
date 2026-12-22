# Empacotamento

var1, *resto, var2 = 1, 2, 3, 4, 5, 6, 7

print(var1)
print(var2)
print(resto)

print()

def somar_argumentos(*args):
    soma = 0

    for numero in args:
        soma += numero

    return soma


soma = somar_argumentos(1,2,3,4,5,6,7,8,9,10)
print(soma)

numeros = 1, 2, 3, 4, 5
print(somar_argumentos(*numeros)) # desempacotamento
