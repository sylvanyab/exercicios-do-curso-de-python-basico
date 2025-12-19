while True:
    num = int(input('Quer ver a tabuada de qual número? '))
    print('\033[1;36m--\033[m' * 15)
    if num < 0:
        break
    for numero in range(1, 11):
        print(f'\033[1;36;45m{num} x {numero:2} = {num * numero:2}\033[m')
    print('\033[1;36m--\033[m' * 15)
   
print('\033[1;31mENCERRANDO O PROGRAMA...\033[m')
