menor = 0
maior = 0
for pessoas in range(1, 6):
    peso = float(input(f'Peso da {pessoas}° pessoa: kg '))
    if pessoas == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print(f'O maior peso lido foi de {maior}kg')
print(f'O menor peso lido foi de {menor}kg')
