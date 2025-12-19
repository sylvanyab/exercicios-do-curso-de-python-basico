print('\033[1;36;45m     Conversor de Números     \033[m')
num = int(input('Digite um número: '))
print()
print('\033[1;36mPara qual base decimal você deseja converter?')
print('''[1] Binário
[2] Octal
[3] Hexadecimal\033[m''')
print()
escolha = int(input('Digite o número da opção escolhida: '))
if escolha == 1: 
    bin = bin(num)[2:]
    print(f'O número {num} em Binário é {bin}')
elif escolha == 2:
    octal = oct(num)[2:]
    print(f'O número {num} em Octal é {octal}')
elif escolha == 3:
    hexa= hex(num)[2:]
    print(f'O número {num} em Hexadecimal é {hexa}')
else:
    print('OPÇÃO INVÁLIDA!')