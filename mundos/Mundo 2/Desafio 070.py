print('\033[1;34m°*' * 15)
print('\033[1;36m        Lojas Starsets    ')
print('\033[1;34m°*\033[m' * 15)
cont = 0
total = 0
maisdemil = 0
maisbarato = 0
nomebarato = ''
while True:
    produto = str(input('Nome do produto: '))
    preco = float(input('Preço: R$'))
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Deseja continuar [S/N]? ')).strip().upper()[0]
    
    total += preco
    cont += 1
    if cont == 1:
        maisbarato = preco
        nomebarato = produto
    else:
        if preco < maisbarato:
            maisbarato = preco
            nomebarato = produto
    
    if preco > 1000:
        maisdemil += 1
    if continuar == 'N':
        break
print()
print(f'O valor total da compra foi \033[1;36mR${total:.2f}\033[m')
print(f'Temos \033[1;36m{maisdemil}\033[m produtos custam mais de R$1000.00')
print(f'O produto mais barato foi \033[1;36m{nomebarato}\033[m que custa \033[1;36mR${maisbarato:.2f}\033[m')
