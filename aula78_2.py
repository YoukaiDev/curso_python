s1 = set()

s1.add('Irineu')
s1.add(1)

print(s1)


s1.update(('Hello World', 1, 2, 3, 4, 5, 5))

print(s1)

# s1.clear()

s1.discard('Irineu')

print(s1)

s1.discard('Hello World')

print(s1)