x = 33

def t1():
    x = 10

    def t2():
        def t3():
            nonlocal x
            x = 77
            print(f't3: {x}')

        t3()
        print(f't2: {x}')

    t2()
    print(f't1: {x}')


t1()

print(x)