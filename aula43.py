try:
    iterador = iter('hello world')

    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))
    print(next(iterador))

except StopIteration:
    print('ACABOU!')

print('\n\n')

iterador_do_range = iter(range(0, 10, 2))
print(next(iterador_do_range))
print(next(iterador_do_range))
print(next(iterador_do_range))
print(next(iterador_do_range))


print('\n\n')

numeros = range(10)

print(numeros[0])
print(numeros[1])


# Iterável é qualquer objeto que retorna um objeto iterador, que é um objeto que sabe como retornar o próximo elemento



print('\n\n\n')

enumerar = enumerate([10, 11, 12, 13, 14, 15, 16]) # o enumerate retorna um iterador especial que retorna uma tupla contendo o índice e o elemento
print(next(enumerar))
print(next(enumerar))
print(next(enumerar))
print(next(enumerar))