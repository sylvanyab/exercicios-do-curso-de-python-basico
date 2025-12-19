from random import randint
numeros = (randint(0, 10), randint(0, 10), randint(0, 10), randint(0, 10), randint(0, 10))
print('Os valores sorteados foram: ', end='')
for n in numeros:
    print(f'\033[1;32m{n}\033[m', end=' ')
print(f'\nO MENOR valor sorteado foi: \033[1;36m{min(numeros)}\033[m')
print(f'O MAIOR valor sorteado foi: \033[1;36m{max(numeros)}\033[m')

