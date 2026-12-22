import sys

sys.setrecursionlimit(1004) # configura a quantidade de chamadas recursivas
# será lançada uma exceção quando chamar a função pela 1004ª vez

def recursiva(inicio=0, fim=4):
    print(inicio, fim)

    if inicio >= fim:
        return fim

    inicio += 1
    return recursiva(inicio, fim)


print(recursiva(0, 10010))