generator_expression = (x for x in range(10000) if x % 2 == 0)

print(next(generator_expression))
print(next(generator_expression))
print(next(generator_expression))
print(next(generator_expression))
print(next(generator_expression))

print('\n')


def generator():
    for i in range(10000):
        yield i

    return 'Fim!'

gen1 = generator()
gen2 = generator()

print(next(gen1))
print(next(gen1))
print(next(gen1))
print(next(gen1))
print(next(gen1))
print(next(gen1))
print(next(gen1))

print()

print(next(gen2))
print(next(gen2))
print(next(gen2))
