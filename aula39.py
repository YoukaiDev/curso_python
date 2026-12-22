nome = 'Irineu dos Santos'
novo_nome = ''

def gerar_nome(nome):
    novo_nome = '*'
    for letra in nome:
        novo_nome += f'{letra}*'

    return novo_nome

print(gerar_nome(nome))
