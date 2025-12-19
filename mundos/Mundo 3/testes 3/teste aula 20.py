def soma(* valores):
    s = 0
    for num in valores:
        s += num
    print(f'Somando os valores {valores} temos {s}')

soma(5, 2)
soma(2, 9, 4)


'''def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] *= 2
        pos += 1
#tudo oque for feito na lista lst vai interferir na lista valores - não é um desempacotamento

valores = [6, 3, 9, 1, 0, 2]
dobra(valores)
print(valores)'''


'''def contador(*num):
    for valor in num:
        print(f'{valor} ', end='')
    print(f'Fim')'''

'''def contador(* num):
    tam = len(num)
    print(f'Recebi os valores {num} e são ao todo {tam} números')
    
    
contador(2, 1, 7)
contador(8, 0)
contador(4, 4, 7, 6, 2)'''
    


'''def soma(a, b):
    print(f'A = {a} e B = {b}')
    s = a + b
    print(f'A soma de A + B = {s}')'''


#programa principal
#soma(4, 5)




'''
#explicitando
soma(a=4, b=5)
#ou
soma(b=5, a=4)'''