'''

    Isso é um docstring

'''


print(__doc__)


multiplas_linhas = '''

    String 
    com                               múltiplas


    linhas.

'''


print(multiplas_linhas)


'''


    Também é um docstring, mas não dá para pegar pela variável __doc__, pois não está no início do escopo do bloco

'''


print(__doc__)