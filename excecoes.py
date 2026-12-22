class MinhaExcecao(Exception):
    ...


def testando():
    try:
        raise Exception('Excecao 1')
    except Exception as error:
        raise MinhaExcecao('Minha Excecao') from error
    
try:
    testando()
except Exception as error:
    print(error.__cause__)