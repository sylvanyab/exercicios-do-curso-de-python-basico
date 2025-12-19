num = 0
tot = 0
soma = 0
while num != 999:
    num = int(input('Digite um número [999 para parar]: '))
    if num != 999:
        tot += 1
        soma = soma + num
print()
print(f'Foram digitados {tot} número(s).')
print(f'E a Soma total dos números digitados foi de {soma}')