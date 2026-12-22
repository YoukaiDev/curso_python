nome = 'Irineu'
idade = 18

def verificar_idade(nome, idade):
    msg = ''
    if idade >= 18:
        msg = 'é maior de idade'
    else:
        msg = 'é menor de idade'

    print(f'{nome} {msg}')

verificar_idade(nome, idade)

print('Idade verificada')