def externa():
    x = 10

    def interna():
        # nonlocal x
        # x = 19
        # print(locals())
        print(interna.__code__.co_freevars)
        print(x)

    interna()

    print(x)

    # return interna


f = externa()

# f()


print('\n\n\n')


def concatenar(valor_inicial=''):
    valor_final = str(valor_inicial)

    def interna(valor_a_concatenar=''):
        nonlocal valor_final
        valor_final += str(valor_a_concatenar)

        return valor_final

    return interna

c = concatenar('a')

print(c())
print(c(''))
print(c('b'))
print(c('c'))
print(c('d'))
print(c('e'))