import random
from time import sleep
sorteios = int(input('Quantos jogos você quer sortear? '))
lista = list()

print(f' -=-=-= SORTEADO {sorteios} JOGOS =-=-=- ')
for n in range(0, sorteios):
    numeros = random.sample(range(1, 61), 6)
    lista.append(numeros)
    for l in lista:
       l.sort()
    print(f'Jogo {n + 1}: {numeros}')
    sleep(0.5)
    
print(f'--------- < Boa sorte > ----------')
