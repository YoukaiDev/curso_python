def fabrica_de_decoradores(a=None, b=None, c=None):
    def fabrica_de_funcoes(func):
        print('Decoradora 1')

        def aninhada(*args, **kwargs): # É esta função, a função mais aninhada, que irá ser executada no lugar da função anotada (decorada)
            print(f'Parâmetros do decorador: {a=}, {b=}, {c=}')
            print('Aninhada')
            res = func(*args, **kwargs)
            return res

        return aninhada

    return fabrica_de_funcoes

@fabrica_de_decoradores(1,2,3) # O Python vai executar o retorno da função fabrica_de_decoradores já que eu executei a função antes do Python executá-la
def soma(x, y):
    return x + y

dez_mais_cinco = soma(10, 5)
print(dez_mais_cinco)

print()

print(soma)