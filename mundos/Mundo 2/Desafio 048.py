soma = 0
cont = 0
for num in range(1, 501, 2):
        if num % 3 == 0:
            soma += num
            cont = cont +  1
print(f'A soma de todos {cont} números ímpares que são múltiplos de três de, 1 até 500 é {soma}.')