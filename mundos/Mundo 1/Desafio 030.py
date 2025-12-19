num = int(input('Digite um número: '))

if num % 2 == 0:
    print('\033[1;32mO número {} é PAR!\033[m'.format(num))
if num % 2 == 1:
    print('\033[1;34mO número {} é ÍMPAR!\033[m'.format(num))
