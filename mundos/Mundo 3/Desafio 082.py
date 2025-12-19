numeros = list()
pares = list()
impares = list()

while True:
    numeros.append(int(input('Digite um número: ')))
    continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()
    if continuar == 'N':
        break
print(f'Você digitou os números {numeros}')

for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)
        
print(f'Os números \033[1;32mPARES\033[m são \033[1;32m{pares}\033[m')
print(f'Os números \033[1;34mÍMPARES\033[m são \033[1;34m{impares}\033[m')