def criar_saudacao(saudacao):
    def saudar(nome):
        return f'{saudacao}, {nome}!'

    return saudar


dar_bom_dia = criar_saudacao('Bom dia')
dar_boa_noite = criar_saudacao('Boa noite')

print(dar_boa_noite('Irineu'))
print(dar_boa_noite('Maria'))
print(dar_bom_dia('Irineu'))
print(dar_bom_dia('Maria'))

print()

print(dar_bom_dia.__closure__[0].cell_contents)
print(dar_boa_noite.__closure__[0].cell_contents)
