x = 10

def test():
    global x
    x = 30912839
    print(f'Local: {x}')

test()
print(f'Global: {x}')

print('\n\n')

def test2():
    x = 230918231290
    def f():
        nonlocal x
        x = 232
        print(f'Local f: {x}')

    f()
    print(f'Local test2: {x}')

test2()
print(x)