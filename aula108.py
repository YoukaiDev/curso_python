from itertools import count

a_partir_do_zero = count()
a_partir_do_dez = count(10)
a_partir_do_vinte_de_dois_em_dois = count(20, 2)

print(next(count().__iter__()))
print(next(range(1).__iter__()))


print('\n\n')


print(hasattr(count(), '__iter__')) # count() é um iterável, pois retorna um iterador (ele mesmo, no caso)
print(hasattr(count(), '__next__')) # count() é um iterador
print(hasattr(range(10), '__iter__')) # range() é um iterável, pois retorna um iterador
print(hasattr(range(10), '__next__')) # não é um iterador


print('\n\n')


print(next(a_partir_do_zero))
print(next(a_partir_do_zero))
print(next(a_partir_do_zero))
print(next(a_partir_do_zero))


print('\n\n')


print(next(a_partir_do_dez))
print(next(a_partir_do_dez))
print(next(a_partir_do_dez))
print(next(a_partir_do_dez))
print(next(a_partir_do_dez))


print('\n\n\n')

print(next(a_partir_do_vinte_de_dois_em_dois))
print(next(a_partir_do_vinte_de_dois_em_dois))
print(next(a_partir_do_vinte_de_dois_em_dois))
print(next(a_partir_do_vinte_de_dois_em_dois))
print(next(a_partir_do_vinte_de_dois_em_dois))
