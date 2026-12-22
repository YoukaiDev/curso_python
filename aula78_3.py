s1 = {1, 2, 3}
s2 = {2, 3, 4}
s3 = s1.difference(s2) # == s1 - s2
# s3 vai conter elementos de s1 que não são elementos de s2

print(s3)


print()

s1 = {1, 2, 3, 4}
s2 = {2, 3, 4, 5}
s3 = s1.union(s2) # == s1 | s2
# s3 vai receber a união de s1 e s2, mas sem ter elementos repetidos obviamente
print(s3)


print()

s1 = {1, 2, 3, 4, 5}
s2 = {3, 4, 5, 6, 7, 8}
s3 = s1.intersection(s2) # == s1 & s2
# s3 vai receber a intersecção entre s1 e s2
print(s3)

print()

s1 = {1, 2, 3, 4, 5}
s2 = {3, 4, 5, 6, 7, 8}
s3 = s1.symmetric_difference(s2) # == s1 ^ s2
# s3 vai receber os elementos que não estão presentes nos dois conjuntos ao mesmo tempo
print(s3)