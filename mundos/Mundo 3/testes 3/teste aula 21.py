# Retornando valores
'''def somar(a=0, b=0, c=0):
    s = a + b + c
    return s

r1 = somar(3, 2, 5)
r2 = somar(2, 2)
r3 = somar(6)

print(f'Os resultados foram {r1}, {r2} e {r3}')'''


'''def teste(b):
    global a # tratar o A com global
    a = 8
    b += 4
    c = 2
    print(f'A dentro vale {a}')
    print(f'B dentro vale {b}')
    print(f'c dentro vale {c}')

a = 5
teste(a)
print(f'A fora vale {a}')'''

# Escopo de váriaveis
'''def teste():
    x = 8 # variavel local - só funciona aqui
    print(f'Na função teste, n vale {n}')
    print(f'Na função teste, x vale {x}')

n = 2 # variavel global - funciona em todo o programa
print(f'no prog principal, n vale {n}')
teste()
print(f'No programa principal, x vale {x}')'''

# -> parâmetros opcionais
def somar(a=0, b=0, c=0):
    """
    -> Faz a soma de três valores e mostra o resultado na tela.
    :param a: o primeiro valor
    :param b: o segundo valor
    :param c: o terceiro valor
    Função criada por Roxie.
    """
    s = a + b + c
    print(f'A soma vale {s}')
    
somar(a=4, b=8)

# -> docs strings

'''def contador(i, f, p):
    """
    - Faz uma contagem e mostra na tela.
    :param i: início da contagem
    :param f: fim da contagem
    :param p: Passo da contagem
    :return: sem retorno
    -> função criada por Roxie
    """
    c = i
    while c <= f:
        print(f'{c} ', end='')
        c+= p
    print('FIM')



#contador(0, 50, 5)


help(contador)'''

# -> interactive help 
'''print(input.__doc__)
help(print)'''