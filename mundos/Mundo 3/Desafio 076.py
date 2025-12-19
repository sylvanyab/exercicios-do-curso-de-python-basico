produtos = ('Guache', 21.60,
            'kit Canetas', 17.40,
            'Lápis de cor', 26.90,
            'Aquarela', 10.50,
            'kit de pinceis', 16.99,
            'Caderno de Desenho', 10.20,
            'Lápis 6B', 1.50,
            'Borracha', 4,
            'Folha sulfite', 10.98)
print('\033[1;33m-' * 40)
print(f'{"LISTAGEM DE PREÇOS":^40}')
print('-' * 40)
for pos in range(0, len(produtos)):
    if pos % 2 == 0:
        print(f'{produtos[pos]:.<30}', end='')
    else:
        print(f'R${produtos[pos]:7.2f}')
print('-' * 40)