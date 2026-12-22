import math

print('Hello World')

def gerador():
    n = -1

    def incrementar():
        nonlocal n
        n += 1

        return n

    return incrementar
