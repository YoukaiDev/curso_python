def multiplicar(*args):
    resultado = 1
    for numero in args:
        resultado *= numero

    return resultado

multiplicacao = multiplicar(1, 2, 3, 4, 5)
print(multiplicacao)


def par_ou_impar(numero):
    if numero % 2 == 0:
        return 'par'

    return 'ímpar'

print(par_ou_impar(2))
print(par_ou_impar(3))
print(par_ou_impar(4))
print(par_ou_impar(5))