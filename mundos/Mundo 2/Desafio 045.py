from random import choice
from time import sleep
print('\033[1;33;44m     VAMOS JOGAR JOKENPÔ?!     \033[m')

usuario = str(input('Qual é a sua jogada: ')).capitalize()

jogada = ['Pedra', 'Papel', 'Tesoura']

computador = choice(jogada)
print()
print('\033[1;33mJO', end='-' )
sleep(1)
print('KEN', end='-')
sleep(1)
print('PÔ\033[m')
sleep(2)
print()

print('\033[1;34m=-\033[m' * 17)
print(f'Jogador escolheu: {usuario}')
print(f'Computador escolheu: {computador}')
print('\033[1;34m=-\033[m' * 17)
print('\033[1;36m')
#pedra
if computador == 'Pedra':
    if usuario == 'Papel':
        print('Você GANHOU! Papel encobre a Pedra!')
    elif usuario == 'Tesoura':
        print('Computador VENCE! Pedra quebra Tesoura!')
    elif usuario == 'Pedra':
        print('EMPATE!')
    else:
        print('JOGADA INVÁLIDA!')

#papel
if computador == 'Papel':
    if usuario == 'Pedra':
        print('Computador VENCE! Papel encobre a Pedra!')
    elif usuario == 'Tesoura':
        print('Você VENCEU! Tesoura corta Papel!')
    elif usuario == 'Papel':
        print('EMPATE!')
    else:
        print('JOGADA INVÁLIDA!')

# Tesoura
if computador == 'Tesoura':
    if usuario == 'Pedra':
        print('Você GANHOU! Pedra quebra a Tesoura!')
    elif usuario == 'Papel':
        print('Computador VENCE! Tesoura corta Papel!')
    elif usuario == 'Tesoura':
        print('EMPATE!')
    else:
        print('JOGADA INVÁLIDA!')
        

