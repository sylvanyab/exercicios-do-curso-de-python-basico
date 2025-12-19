from random import randint
from time import sleep
palpites = 0

print('\033[1;35;m=-' * 28)
print('\033[36mVocê consegue adivinhar em qual número estou pensando?!\033[m')
print('\033[1;35m=-' * 28)
print()

computador = randint(0, 10)
usuario = int(input('De 0 até 10. Qual é o seu palpite? '))
print('PROCESSANDO...')
sleep(0.5)

while computador != usuario:
    if usuario < computador:
        print(f'Mais...Tente novamente')
    elif usuario > computador:
        print(f'Menos....Tente novamente')
    usuario = int(input('De 0 até 10. Qual é o seu palpite? '))
    palpites += 1
print(f'Vocé precisou de {palpites} palpites para vencer!')


'''if usuario == computador:
    print('Você ACERTOU!!!')
else:
    print('Você ERROU!!!')
    print(f'Eu pensei no número {computador}')'''

