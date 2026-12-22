frase = 'Olha só! que coisa interessante'
lista_palavras = frase.split()
lista_caracteres = list(frase)
lista_frases = frase.split('!')

print(lista_palavras)
print(lista_caracteres)
print(lista_frases)


frase_com_letras_separadas = '-'.join(lista_caracteres)
frase_restaurada = ''.join(lista_caracteres)

print(frase_com_letras_separadas)
print(frase_restaurada)
