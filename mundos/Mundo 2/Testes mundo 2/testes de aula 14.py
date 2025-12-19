n = 1
par = impar = 0 # é possível fazer isso
while n != 0:
    n = int(input('Digite uma valor: '))
    if n != 0:
        if n % 2 == 0:
            par += 1
        else:
            impar += 1
print(f'Você digitou {par} números pares e {impar} números ímpares!')
