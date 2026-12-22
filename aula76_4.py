pessoa = { 'nome': 'Irineu' }

# diferença entre setdefault e get
# setdefault cria uma chave com o valor especificado caso ela não exista e retorna seu valor
# get retorna o valor da chave caso ela exista (não cria uma chave); caso contrário, retorna um valor padrão especificado

print(pessoa)

print(pessoa.setdefault('sobrenome', 'dos Santos'))

print(pessoa)

print(pessoa.get('idade', 23))

print(pessoa)


print()


# pop([chave]) elimina a chave igual a instrução del, porém retorna o valor da chave eliminada
sobrenome = pessoa.pop('sobrenome')

print(pessoa)
print(sobrenome)

print()

pessoa['sobrenome'] = 'da Silva'
pessoa['hobbies'] = ['ler', 'mangá', 'anime', 'dorama']
pessoa['idade'] = 29

print(pessoa)

valor_da_ultima_chave = pessoa.popitem() # remove a última chave criada e retorna seu valor

print(pessoa)
print(valor_da_ultima_chave)

print()
print()
print()

# atualizando um dicionário com outro dicionário
# posso atualizar e criar chaves utilizando um outro dicionário

pessoa.update({
    'nome': 'Josué',
    'profissao': 'Analista de Sistemas'
})


print(pessoa)

# outros formas de usar update

pessoa.update(matricula=2932902)

print(pessoa)

tupla = (('endereco', 'rua a, mirando, 181'), ('telefone', [212121212121, 212132898731]))

pessoa.update(tupla)
print(pessoa)