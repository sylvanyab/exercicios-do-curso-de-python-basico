from time import sleep
def maior(* numeros):
    cont = maior = 0
    print('-=' * 25)
    print('Analisando os valores passados...')    
    for n in numeros:
        print(f'{n}', end=' ', flush=True)
        sleep(0.5)
        if cont == 0:
            maior = n
        else:
            if n > maior:
                maior = n
        cont += 1
    print(f'Foram informados {len(numeros)} valores ao todo.')
    print(f'O maior valor informado foi {maior}')


#programa principal
maior(7, 9, 10, 3, 5, 2)
maior(2, 5, 8)
maior(2,1)
maior(4)
maior()
