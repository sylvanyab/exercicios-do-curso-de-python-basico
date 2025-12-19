pessoas = list()
dado = list()
menor = 0
maior = 0
while True:
    dado.append(str(input('Nome: ')))
    dado.append(float(input('Peso: ')))
    continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()
    if len(pessoas) == 0:
        menor = maior = dado[1]
    else:
        if dado[1] > maior:
            maior = dado[1]
        if dado[1] < menor:
            menor = dado[1]
        
    pessoas.append(dado[:])
    dado.clear()
    if continuar == 'N':
        break    
print(f'Foram cadastradas {len(pessoas)} Pessoas')


print(f'O maior peso foi de {maior:.1f}Kg. Peso de ', end='')
for p in pessoas:
    if p[1] == maior:
        print(f'[{p[0]}]', end='')

print(f'\nO menor peso foi de {menor:.1f}Kg.', end='')
for p in pessoas:
    if p[1] == menor:
        print(f'[{p[0]}]', end='')
        
        