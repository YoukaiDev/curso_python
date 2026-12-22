def decoradora(func, valor):
    print('Decoradora 1')
    print(valor)

    def aninhada(*args, **kwargs):
        print('Aninhada')
        res = func(*args, **kwargs)
        return res

    return aninhada

valor = 'Para passar argumentos para uma função decoradora, \
    basta criar uma função que encapsula e retorna a função decoradora' \
    ' e executá-la, passando os argumentos. O Python pegará a função decoradora' \
    'retornada e a executará.'

def passa_argumento_para_decoradora(valor):
    def interna(func):
        return decoradora(func, valor)

    return interna

@passa_argumento_para_decoradora(valor) # A função "decoradora" é executada assim que uma função é anotada por ela
def soma(x, y):
    return x + y

dez_mais_cinco = soma(10, 5)
print(dez_mais_cinco)

print()

print(soma)