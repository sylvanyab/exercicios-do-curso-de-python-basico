from random import randint
# pares = 0, 2, 4, 6, 8
# impares = 1, 3, 5, 7, 9
print('\033[1;36m=-' * 15)
print('\033[1;34mVAMOS JOGAR ÍMPAR OU PAR ?!?!')
print('\033[1;36m=-\033[m' * 15)

vitorias = 0
while True:
    usuario = int(input('Diga um número: '))
    escolha = ' '
    while escolha not in 'PI':
        escolha =  str(input('ÍMPAR ou PAR? [I/P]: ')).strip().upper()[0]
    computador = randint(0, 10)
    resultado = computador + usuario
    print('--' * 15)
    print(f'Você jogou {usuario} e o computador {computador}.', end=' ')
    
    if escolha == 'P':
        if resultado % 2 == 0:
            vitorias += 1
            print(f'Total de {resultado} deu PAR')
            print('--' * 15)
            print('\033[1;32mVocê GANHOU!!\033[m')
            print()
        if resultado % 2 != 0:
            print(f'Total de {resultado} deu ÍMPAR')
            print('--' * 15)
            print('\033[1;31mVocê PERDEU!\033[m')
            break
    if escolha == 'I':
        if resultado % 2 != 0:
            vitorias += 1
            print(f'Total de {resultado} deu ÍMPAR')
            print('--' * 15)
            print('\033[1;32mVocê GANHOU!!\033[m')
            print()
        if resultado % 2 == 0:
            print(f'Total de {resultado} deu PAR')
            print('--' * 15)
            print('\033[1;31mVocê PERDEU!\033[m')
            break
print(f'Você ganhou {vitorias} vezes!')