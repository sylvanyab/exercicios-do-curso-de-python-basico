def area(b, h):
    print('--' * 20)
    a = b * h
    print(f'A área de um terreno {b}x{h} é de {a}m²')
    

#programa principal   
print('\033[1;32m    Controle de Terrenos   ')
print('--' * 15)
b = float(input('\033[mLARGURA (m): '))
h = float(input('COMPRIMENTO (m): '))
area(b, h)