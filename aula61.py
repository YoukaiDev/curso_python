"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados: 
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O primeiro dígito do CPF é 7
"""


"""
Calculo do segundo dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF,
MAIS O PRIMEIRO DIGITO,
multiplicando cada um dos valores por uma
contagem regressiva começando de 11

Ex.:  746.824.890-70 (7468248907)
   11 10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0  7 <-- PRIMEIRO DIGITO
   77 40 54 64 14 24 40 36  0 14

Somar todos os resultados:
77+40+54+64+14+24+40+36+0+14 = 363
Multiplicar o resultado anterior por 10
363 * 10 = 3630
Obter o resto da divisão da conta anterior por 11
3630 % 11 = 0
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O segundo dígito do CPF é 0
"""



import re

class CPFPatternNotMatched(Exception):
    ...

class InvalidCPF(Exception):
    ...



def validar_padrao(cpf):
    cpf = cpf.strip()
    padrao = r'[0-9]{3}.[0-9]{3}.[0-9]{3}-[0-9]{2}'

    return bool(re.fullmatch(padrao, cpf))



def multiplicar_digitos(digitos, contagem):
    novos_digitos = []
    for digito in digitos:
        novos_digitos.append(digito * contagem)
        contagem -= 1

    return novos_digitos



def obter_dois_ultimos_digitos(cpf):
    digitos = cpf.split('-')[1]

    return [int(digitos[0]), int(digitos[1])]



def obter_primeiros_nove_digitos(cpf):
    digitos = cpf.split('-')[0].split('.')
    digitos = ''.join(digitos)
    digitos = list(digitos)

    for i in range(len(digitos)):
        digitos[i] = int(digitos[i])

    return digitos



def calcular_digito(digitos):
    soma = 0
    for digito in digitos:
        soma += digito

    multiplicacao = soma * 10

    resto_da_divisao = multiplicacao % 11

    digito_obtido = 0 if resto_da_divisao > 9 else resto_da_divisao

    return digito_obtido



def obter_digito(cpf, primeiro_digito = None):
    digitos = obter_primeiros_nove_digitos(cpf)
    contagem = 10

    if primeiro_digito is not None:
        digitos.append(primeiro_digito)
        contagem = 11

    digitos_multiplicados = multiplicar_digitos(digitos, contagem)
    digito_obtido = calcular_digito(digitos_multiplicados)

    return digito_obtido



def validar_dois_ultimos_digitos(cpf):
    ultimos_digitos = obter_dois_ultimos_digitos(cpf)
    primeiro_digito = obter_digito(cpf)
    segundo_digito = obter_digito(cpf, primeiro_digito)

    sao_validos = primeiro_digito == ultimos_digitos[0] and segundo_digito == ultimos_digitos[1]

    return sao_validos


def verificar_cpf():
    try:
        cpf = input('Digite seu CPF (XXX.XXX.XXX-XX): ')
        cpf = cpf.strip()

        if not validar_padrao(cpf):
            raise CPFPatternNotMatched()

        if not validar_dois_ultimos_digitos(cpf):
            raise InvalidCPF()

        print('CPF válido!')
    except CPFPatternNotMatched:
        print('CPF não está de acordo com o exemplo ou contém letras ou outros caracteres não permitidos!')
    except InvalidCPF:
        print('CPF inválido!')


while True:
    verificar_cpf()
    print('\n\n')
