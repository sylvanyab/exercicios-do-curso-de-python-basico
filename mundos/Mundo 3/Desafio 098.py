from time import sleep
def contador(i, f, p):
    print('-~' * 20)
    if p == 0:
        p = 1
    if p < 0:
        p *= -1
    print(f'Contagem de {i} até {f} de {p} em {p}:')
    sleep(1)
    if i < f:
        for c in range(i, f + 1, p):
            print(f'{c}',  end=' ', flush=True) # FLUSH=TRUE -> mostra o print imediantamente, util em contagems, progressos e animaçãoes 
            sleep(0.5)
    else:
        for c in range(i, f - 1, -p):
            print(f'{c}', end=' ', flush=True) 
            sleep(0.5)
    print('FIM!')


#programa principal
contador(1, 10, 1)
contador(10, 0, -2)

print('-~' * 20)
print('Agora é a sua vez de personalizar a contagem!')
i = int(input('Início: '))
f = int(input('Fim: '))
p = int(input('Passo: '))
contador(i, f, p)
