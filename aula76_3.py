import copy

d1 = {
    'c1': 1,
    'c2': 2,
    'l1': [1, 2, 3]
}

d2 = d1.copy()

d2['c1'] = 1283910281
d2['l1'][0] = 'dklajsdl'

print(d1)
print()
print(d2)

print()

d3 = copy.deepcopy(d2)

d3['l1'][0] = 'Hello World, bro!'

print(d1)
print(d2)
print(d3)