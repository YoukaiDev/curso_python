class InvalidOption(Exception):
    ...

class EmptyList(Exception):
    ...

lista_de_compras = []

while True:
    opcao = input('Selecione uma opção\n[i]nserir [a]pagar [l]istar [e]svaziar: ')
    opcao = opcao.lower()

    try:
        if opcao not in 'iale':
            raise InvalidOption
        
        match opcao:
            case 'i':
                compra = input('Informe a compra: ')
                compra = compra.capitalize()
                lista_de_compras.append(compra)
                print(f"Compra '{compra}' adicionada à lista!\n")
            case 'a':
                if not lista_de_compras:
                    raise EmptyList
    
                indice = int(input('Informe o índice da compra a ser removida: '))

                if indice < 0 or indice >= len(lista_de_compras):
                    raise IndexError
                
                compra = lista_de_compras[indice]
                del lista_de_compras[indice]
                print(f"Compra '{compra}' foi removida da lista!\n")
            case 'l':
                if not lista_de_compras:
                     raise EmptyList

                for indice, compra in enumerate(lista_de_compras):
                     print(indice, compra)
                print()
            case 'e':
                if not lista_de_compras:
                     raise EmptyList
                lista_de_compras.clear()
                print('A lista de compras foi esvaziada!\n')
    except InvalidOption:
        print('Opção inválida!\n')
    except EmptyList:
        print('A lista de compras está vazia!\n')
    except IndexError:
        print('Índice inválido!\n')
    except ValueError:
        print('Informe um número inteiro!\n')

