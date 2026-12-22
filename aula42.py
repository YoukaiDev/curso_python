frase = 'O Python é uma linguagem de programação'\
    'multiparadigma. '\
    'Python foi criado por Guido van Rossum.'


def mostrar_letra_mais_frequente(texto):
    texto = texto.lower()
    letra_mais_frequente = None
    maior_numero_de_ocorrencias = 0
    for letra in texto:
        if letra == ' ':
            continue
        
        numero_de_ocorrencias = texto.count(letra)

        if numero_de_ocorrencias > maior_numero_de_ocorrencias:
            maior_numero_de_ocorrencias = numero_de_ocorrencias
            letra_mais_frequente = letra

    return {'letra': letra_mais_frequente, 'ocorrencias': maior_numero_de_ocorrencias}


print(mostrar_letra_mais_frequente(frase))