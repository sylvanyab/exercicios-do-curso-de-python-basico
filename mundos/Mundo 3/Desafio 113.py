def leiaInt(msg):
    while True:
        try:
            num = int(input(msg))
        except (ValueError, TypeError):
            print('\033[1;31mERRO: Por favor, digite um número real válido.\033[m')
            continue
        except (KeyboardInterrupt):
            print('Usuário preferiu não digitar esse número')
            return 0
        else:
            return num
        
        
def leiaFloat(msg):
    while True:
        try:
            num = float(input(msg))
        except (ValueError, TypeError):
            print('\033[1;31mERRO: Por favor, digite um número real válido.\033[m')
            continue
        except (KeyboardInterrupt):
            print('Usuário preferiu não digitar esse número')
            return 0
        else:
            return num

num_int= leiaInt('Digite um Inteiro: ')
num_real = leiaFloat('Digite um Real: ')
print(f'O valor inteiro digitado foi {num_int} e o real foi {num_real}')
