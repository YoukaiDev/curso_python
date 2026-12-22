'''
    Desempacotamento
'''

nomes = ['Maria', 'Helena', 'Luiz']

nome, *_ = nomes

print(nome) # Maria
print(_) # ['Helena', 'Luiz']

print('\n\n')


frutas = ['Maçã', 'Pera', 'Goiaba', 'Uva']
*f, uva = frutas
print(f) # ['Maçã', 'Pera', 'Goiaba']
print(uva) # Uva


print('\n\n')

disciplinas = ['Matemática', 'Português', 'Lógica', 'Específica']
matematica, *d, especifica = disciplinas
print(matematica) # Matemática
print(d) # ['Português', 'Lógica']
print(especifica) # Específica