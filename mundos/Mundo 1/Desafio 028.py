import random
from time import sleep

print('\033[1;35;m=-' * 28)
print('\033[36mVocê consegue adivinhar em qual número estou pensando?!\033[m')
print('\033[1;35m=-' * 28)
print()

computador = random.randint(0,5)

usuario = int(input('De 0 até 5. Qual é o seu pálpite? '))
print()
print('\033[36;45mPROCESSANDO....\033[m', '\033[1;35m')
sleep(3)
print()
if usuario == computador:
    print('PARABÉNS! Você ACERTOU!!!')
else:
    print('Você ERROU!!! O número que pensei foi {}!'.format(computador))

print( )

print('{:-^55}'.format(' Fim '))
