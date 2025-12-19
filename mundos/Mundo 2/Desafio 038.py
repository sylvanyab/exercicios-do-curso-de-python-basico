num1 = int(input('1° número: '))
num2 = int(input('2° número: '))
print(f'Entre o número {num1} e o {num2} ...')

if num1 > num2:
    print(f'\033[1;32mO PRIMEIRO valor é o MAIOR\033[m')
elif num2 > num1:
    print(f'\033[1;34mO SEGUNDO valor é o MAIOR\033[m')
elif num1 == num2:
    print(f'\033[1;31mNÃO EXISTE valor maior, os dois são IGUAIS\033[m')
