print('\033[1;36m°~°~°~° Lojas fall outher °~°~°~°\033[m')

print()

produto = float(input('Qual é valor do produto? R$'))

print()
print('\033[1;34mComo você deseja Deseja pagar?')
print('''[1] À vista com dinheiro/Cheque - 10% de desconto
[2] À vista com cartão - 5% de desconto
[3] Parcelar em até 2x no cartão - Sem juros
[4] 3x ou mais no cartão -20% de juros
\033[m''')
pagamento = int(input('Digite o número da opção desejada: '))

if pagamento == 1:
    # 10% de decesconto
    valor_final = produto - (produto * 10 /100)
    print(f'Você irá pagar R${valor_final:.2f}, à vista com dinheiro/cheque.')
elif pagamento == 2:
    # 5% de desconto
    valor_final = produto - (produto * 5/100)
    print(f'Você irá pagar R${valor_final:.2f}, à vista no cartão.')
elif pagamento == 3:
    parcelas2 = produto / 2
    print(f'Em 2x sem juros as parcelas ficaram R${parcelas2:.2f}')
    print(f'O valor total do produto é {produto:.2f}')
elif pagamento == 4:
    parcelas = int(input('Quantidade de parcelas: '))
    valor_final = produto + (produto * 20 / 100)
    valor_parcelado = valor_final / parcelas
    print(f'Em {parcelas}x com juros as parcelas são de R${valor_parcelado:.2f}')
    print(f'O valor final é de R${valor_final:.2f}')
 
    

    




