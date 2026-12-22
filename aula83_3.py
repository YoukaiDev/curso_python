def mostrar_argumentos_nomeados(*args, **kwargs):
    # *args -> Empacota os argumentos posicionais em uma tupla
    print(args)


    # **kwargs -> Empacota argumentos nomeados em um dicionário
    print(kwargs)

mostrar_argumentos_nomeados(1, 2, nome='Irineu', sobrenome='dos Santos', idade=21)
# Se você colocar um argumento nomeado, tudo que vier após ele será argumento nomeado



print()
print()


# Desempacotamento na chamada

pessoa = {
    'nome': 'Irineu',
    'sobrenome': 'dos Santos'
}


def saudar(nome, sobrenome):
    print(f'Olá, {nome} {sobrenome}!')


saudar(**pessoa)
saudar('Maria', 'Dolores')