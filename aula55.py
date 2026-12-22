import decimal

numero_1 = decimal.Decimal('0.1')
numero_2 = decimal.Decimal('0.7')
numero_3 = numero_1 + numero_2

print(numero_3)
print(type(numero_3))

numero_4 = round(numero_3, 2)

print(numero_4)