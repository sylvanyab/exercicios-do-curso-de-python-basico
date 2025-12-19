geral = [[], []]

for c in range(7):
    numero = int(input(f'Digite o {c + 1}° número: '))
    if numero % 2 == 0:
        geral[0].append(numero)
    else:
        geral[1].append(numero)
print('--' * 30)
geral[0].sort()
print(f'Os números PARES digitados foram: {geral[0]}')
geral[1].sort()
print(f'Os números ÍMPARES digitados foram: {geral[1]}')
print(numero)