def aumentar(n, aum, fmt=False):
    vf = n + (n * aum / 100)
    return vf if fmt is False else moeda(vf)
    
    
def diminuir(n, dim, fmt=False):
    vf = n - (n * dim / 100 )
    return vf if fmt is False else moeda(vf)
    
def dobro(n, fmt=False):
    r = n * 2
    return r if fmt is False else moeda(r)
    
    
def metade(n, fmt=False):
    r = n / 2
    return r if fmt is False else moeda(r)


def moeda(n, fmt=False):
    return f'R${n:>.2f}'.replace('.', ',')


def resumo(n=0, aum=10, dim=5):
    print('-' * 35)
    print(f'{"RESUMO DO VALOR":^35}')
    print('-' * 35)
    print(f'Preço analisando: \t{moeda(n)}')
    print(f'Dobro do preço: \t{dobro(n, True)}')
    print(f'Metade do preço: \t{metade(n, True)}')
    print(f'{aum}% de aumento: \t{aumentar(n, aum, True)}')
    print(f'{dim}% de Redução: \t{diminuir(n, dim, True)}')
    print('-' * 35)


