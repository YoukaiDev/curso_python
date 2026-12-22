def criar_pergunta(pergunta, opcoes, resposta):
    return {
        'Pergunta': pergunta,
        'Opções': opcoes,
        'Resposta': resposta
    }

perguntas = [
    criar_pergunta(
        'Quanto é 2+2?',
        ['1', '3', '4', '5'],
        '4'
    ),
    criar_pergunta(
        'Quanto é 5*5?',
        ['25', '55', '10', '51'],
        '25'
    ),
    criar_pergunta(
        'Quanto é 10/2?',
        ['4', '5', '2', '1'],
        '5'
    )
]


def verificar_resposta(pergunta, resposta):
    return pergunta['Resposta'] == pergunta['Opções'][resposta]

acertos = 0
for pergunta in perguntas:
    print(f'Pergunta: {pergunta['Pergunta']}')
    print('Opções:')

    for indice, opcao in enumerate(pergunta['Opções']):
        print(f'{indice}) {opcao}')

    resposta = int(input('Escolha uma opção: '))

    if verificar_resposta(pergunta, resposta):
        print('Acertou! O\n')
        acertos += 1
    else:
        print('Errou!!! X\n')

print(f'Você acertou {acertos} de {len(perguntas)}.')