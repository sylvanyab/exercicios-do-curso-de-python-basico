num = 0
resposta = ''
soma = 0
media = 0
tot = 0
menor = 0
maior = 0
while resposta != 'N':
    num = int(input('Digite um valor: '))
    resposta = str(input('Deseja continuar? [S/N]: ')).upper()
    soma += num
    tot += 1
    #
    if tot == 1:
        menor = num
        maior = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
     #   
media = soma / tot
print(f'- A média entre os números digitados é de {media:.1f}')
print(f'- O MENOR valor lido foi {menor} e o MAIOR foi {maior}')