def externa():
    a = 10
    b = 33

    def interna():
        # nonlocal a 
        a = 239821098
        print(interna.__code__.co_freevars)

        print(a, b)

    return interna

f = externa()

f()