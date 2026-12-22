i = 0
e = 6
while i < e:
    print(i)

    if (i == 6):
        break

    i += 1

else:
    # Só será executado se a condição for falsa, ou seja, se chegar a última iteração
    # Ou, melhor, se não for interrompido por um break
    print('Percorreu até o final')

print('Fora do while')
