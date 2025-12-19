valores = list()
while True:
    numero = int(input('Digite um valor: '))
    if numero not in valores:
        valores.append(numero)
        print('\033[1;34mValor adicionado com sucesso!\033[m')
    else:
        print('\033[1;31mEsse valor não será adicionado porque já está na lista!\033[m')
    
    continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()
    if continuar == 'N':
        break
valores.sort()
print('\033[1;33m--\033[m' * 20)
print(f'Os valores digitados foram\033[1;33m {valores}')
     