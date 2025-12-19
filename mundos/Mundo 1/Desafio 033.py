num1 = int(input('Primeiro número: '))
num2 = int(input('Segundo número: '))
num3 = int(input('Terceiro número: '))

if num1 > num2:
    if num1 > num3: 
        print('O maior número digitado foi o {}'.format(num1))
if num1 < num2:
    if num1 < num3:
        print('O menor número digitado foi o {}'.format(num1))
        
             
if num2 > num1:
    if num2 > num3:
        print('O maior número digitado foi o {}'.format(num2))
if num2 < num1:
    if num2 < num3:
        print('O menor número digitado foi o {}'.format(num2))
        
        
        
if num3 > num1:
    if num3 > num2:
        print('O maior número digitado foi o {}'.format(num3))
if num3 < num1:
    if num3 < num2:
        print('O menor número digitado foi o {}'.format(num3))
