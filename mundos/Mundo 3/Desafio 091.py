from random import randint
from time import sleep
from operator import itemgetter
game = {'jogador1':randint(1, 6),
        'jogador2':randint(1, 6),
        'jogador3':randint(1, 6),
        'jogador4':randint(1, 6)}
            
ranking = list()
print('Valores Sorteados...')
print('--' *11)
for j, n in game.items():
    print(f'O {j} tirou {n}')
    sleep(1)

ranking = sorted(game.items(), key=itemgetter(1), reverse=True)
print('+-' * 12)
for i, v in enumerate(ranking):
    print(f'{i + 1}° lugar: {v[0]} com {v[1]}')
    
        