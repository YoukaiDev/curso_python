try:
    numero = float(input('Vou dobrar o número que você digitar: '))
    dobro_de_numero = numero * 2
    print(f'O dobro de {numero} é {dobro_de_numero:.2f}')
except ValueError:
    print('Você informou um valor não numérico...')