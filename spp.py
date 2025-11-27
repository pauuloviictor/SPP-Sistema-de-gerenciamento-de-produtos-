usuario = input('Olá tudo bem? Digite seu nome aqui: ')
print(f'Olá {usuario} seja bem-vindo. Iniciando progama...')

lista_de_produtos= ['Uva', 'Laranja', 'Banana', 'Abacaxi', 'Maracujá', 'Manga']

while True:
    print('Opções do menu:')
    print('[1] Adicionar produto:')
    print('[2] Remover produto:')
    print('[3] Listar produtos:')
    print('[4] Sair:')

    opcao = input('Selecione uma opção.')

    if opcao == '1':
        produto= input('Qual produto você deseja adiconar?')
        lista_de_produtos.append(produto)
        print(f'{produto} adicionado com sucesso!')

    elif opcao == '2':
        produto= input('Qual produto você deseja remover?')
        lista_de_produtos.remove(produto)
        print(f'{produto} removido com sucesso!')

    elif opcao == '3':
        print(lista_de_produtos)

    elif opcao == '4':
        print('Saindo do progama...')
        break

    else:
        print('Opção Inválida.')
       