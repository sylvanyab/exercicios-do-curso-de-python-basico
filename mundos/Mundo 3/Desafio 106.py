from time import sleep
def escreva(msg):
    tamanho = len(msg) + 4
    print('-' * tamanho)
    print(f'  {msg} ')
    print('-' * tamanho)
    
    
# programa principal
while True:
    print('\033[1;46m', end='')
    escreva('SISTEMA DE AJUDA pyHELP')
    opc = str(input('\033[mFunção ou Biblioteca > '))
    if opc.upper() == 'FIM':
        break
    print()
    print('\033[1;37;45m', end='')
    escreva(f'Acessando o manual do comando \'{opc}\'')
    sleep(0.5)
    print('\033[30;47m')
    help(opc)
    print('\033[m')

print('\033[1;41m')
escreva('PROGRAMA DE AJUDA ENCERRADO...')
    