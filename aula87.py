lista = ['a', 1, 1.1, True, [0, 1, 2], (1,2), {0,1}, {'nome': 'Luiz'}]

print(lista)

for item in lista:
    if isinstance(item, set):
        item.add(5)
        print(f'Is "{item}" Set? {isinstance(item, set)}')

    if isinstance(item, str):
        print(f'Is "{item}" String? {isinstance(item, str)}')

    if isinstance(item, (int, float)) and not isinstance(item, bool):
        print(f'Is "{item}" Integer or Float? {isinstance(item, (int, float))}')

print(lista)