from random import randint
from time import sleep
numeros = [0, 0, 0, 0, 0]
def sorteia():
    print(f'Sorteado {len(numeros)} valores da lista: ', end = '')
    for i in range(len(numeros)):
        numeros[i] = randint(1, 10)
        print(f'{numeros[i]}', end=' ', flush = True)
        sleep(0.5)
    print('PRONTO!')
#
def somaPar(lista):
    somapar = 0
    print(f'Somando os valores \033[1;36mpares\033[m de ', end='')
    for i, n in enumerate(numeros):
        if numeros[i] % 2 == 0:
            print(f'\033[1;36m', end='')
            somapar += numeros[i]
        else:
            print(f'\033[1;31m', end='')
        print(f'{n}', end=' ')
    print(f'\033[mtemos: {somapar}')


#programa principal  
sorteia()
somaPar(numeros)