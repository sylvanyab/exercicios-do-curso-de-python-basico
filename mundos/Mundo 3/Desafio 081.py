numeros = list()
while True:
    numeros.append(int(input('Digite um valor: ')))
    continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()
    if continuar == 'N':
        break
print('\033[1;32m--' * 20)
print(f'Foram digitados {len(numeros)} números')
numeros.sort(reverse = True)
print(f'Valores em ordem decrescente {numeros}')

if 5 in numeros:
    print('\033[1;32mO Número 5 está na lista!\033[m')
else:
    print('\033[1;33mO Número 5 não está na lista!\033[m')