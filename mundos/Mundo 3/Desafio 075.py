num1 = int(input('Digite o 1° número: '))
num2 = int(input('Digite o 2° número: '))
num3 = int(input('Digite o 3° número: '))
num4 = int(input('Digite o 4° número: '))
numeros = (num1, num2, num3, num4)
print('Você digitou os números:',numeros)
print()

print(f'- O valor 9 apareceu {numeros.count(9)} vez(es)')

# aparecimento do número 3
if 3 in numeros:
    print(f'- O número 3 foi digitado na {numeros.index(3) + 1}° posição')
else:
    print(f'- O número 3 não foi digitado nenhuma vez.')

print('- Os números pares digitados foram: ', end='')
#pares

for n in numeros:
    if n % 2 == 0:
         print(n, end=' ')
    