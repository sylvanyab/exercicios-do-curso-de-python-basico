def fatorial(num, show=False):
    """
    -> Calcula o fatorial de n.
    :param n: O número a ser calculado
    :param show: (opcional) Mostrar ou não a conta.
    :return: O valor do Fatorial de um número n
    
    """
    print('\033[1;33m--' * 24)
    f = 1
    for c in range(num, 0, -1):
        f*=c
        if show:
            if c > 1:
                print(f'{c} x\033[1;33m', end=' ')
            else:
                print(f'{c} = \033[m', end='')
    return f'\033[1;37;41m{f}\033[m'            


#programa principal
f1 = fatorial(5, True)
print(f1)
#help(fatorial)