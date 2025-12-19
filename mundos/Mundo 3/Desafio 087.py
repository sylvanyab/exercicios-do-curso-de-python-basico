matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

soma_pares = soma_3 = maior_2 = 0

for l in range(0, 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]: '))
print('-=' * 20)

for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
    if matriz[l][c] % 2 == 0:
        soma_pares += matriz[l][c]
    print()
print('-=')
print(f'A soma dos valores é {soma_pares}')
for l in range(0, 3):
    soma_3 += matriz[l][2]
print(f'A soma dos valores da terceira coluna é {soma_3}')
for c in range(0, 3):
    if c == 0:
        mai = matriz[1][c]
    elif matriz[1][c] > mai:
        mai = matriz[1][c]
print(f'O maior elemento da segunda linha é {mai}')