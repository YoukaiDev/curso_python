x = 'global'

def f1():
    global x
    x = 'f1'

    def f2():
        global x
        x = 'f2'
        print(f'f2: {x}')

    f2()
    print(f'f1: {x}')


f1()
print(f'global: {x}')