import re

''' Calculadora '''

class InvalidOperator(Exception):
    pass

while True:
    sair = input('Deseja sair ([s]im)? ')
    sair = sair.lower()

    if (sair == 's'):
        print('\n\nVocê saiu!')
        break

    primeiro_operando = None
    segundo_operando = None
    operador = None
    resultado = None

    try:
        primeiro_operando = float(input('\nPrimeiro operando: '))
        operador = input('Operador (+-*/): ')
        operador = operador.strip()

        operador_invalido = operador not in '+-*/'

        if operador_invalido:
            raise InvalidOperator


        segundo_operando = float(input('Segundo operando: '))
    except ValueError:
        print('Operando inválido!\n')
        continue
    except InvalidOperator:
        print('Operador inválido!\n')
        continue


    match operador:
        case '+':
            resultado = primeiro_operando + segundo_operando
        case '-':
            resultado = primeiro_operando - segundo_operando
        case '*':
            resultado = primeiro_operando * segundo_operando
        case '/':
            resultado = primeiro_operando / segundo_operando

    print(f'{primeiro_operando} {operador} {segundo_operando} = {resultado}\n')