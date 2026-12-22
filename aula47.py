palavra_secreta = 'perfume'
tentativas = 0
acertos = ''

while True:
    palavra_formatada = ''

    letra_digitada = input('Digite uma letra: ')
    letra_digitada = letra_digitada.lower().strip()
    tentativas += 1
    
    if len(letra_digitada) != 1:
        print('Digite apenas uma letra, por favor!\n')
        continue

    if (letra_digitada not in acertos) and (letra_digitada in palavra_secreta):
        acertos += letra_digitada

    for letra in palavra_secreta:
        if letra in acertos:
            palavra_formatada += letra
        else:
            palavra_formatada += '*'

    print(f'Palavra formatada: {palavra_formatada}')

    if palavra_formatada == palavra_secreta:
        print('\n\nVocê acertou! Parabéns')
        print(f'A palavra era: {palavra_secreta}')
        print(f'Foram {tentativas} tentativas!\n')
        break
