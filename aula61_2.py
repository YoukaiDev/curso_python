import random

def multiplicar_digitos(digitos):
    contagem = len(digitos) + 1
    digitos_multiplicados = []

    for i in range(len(digitos)):
        digitos_multiplicados.append(digitos[i] * contagem)
        contagem -= 1

    return digitos_multiplicados

def obter_digito(digitos):
    digitos_multiplicados = multiplicar_digitos(digitos)
    soma = 0

    for digito in digitos_multiplicados:
        soma += digito

    multiplicacao = soma * 10
    resto = multiplicacao % 11

    digito_obtido = 0 if resto > 9 else resto

    return digito_obtido

def gerar_cpf():
    digitos = []

    for i in range(9):
        digitos.append(random.randint(0, 9))

    digitos.append(obter_digito(digitos))
    digitos.append(obter_digito(digitos))

    for i in range(len(digitos)):
        digitos[i] = str(digitos[i])

    cpf = ''.join(digitos)
    print(cpf)


for i in range(100):
    gerar_cpf()