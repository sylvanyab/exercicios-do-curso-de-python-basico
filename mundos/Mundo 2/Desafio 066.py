tot = 0
soma = 0
while True:
    num = int(input('Digite um número [999 para parar]: '))
    if num == 999:
        break
    tot += 1
    soma += num
print(f'Foram digitados ao todo \033[1;34m{tot}\033[m números.')
print(f'A soma total entre eles foi de \033[1;34m{soma}\033[m.')
