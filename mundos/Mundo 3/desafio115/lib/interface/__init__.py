def linha(tam=35):
    return '-' * tam


def titulo(msg):
    print(linha())
    print(msg.center(35))
    print(linha())
    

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


def menu(lista):
    titulo('MENU PRINCIPAL')
    c = 1
    for item in lista:
        print(f'\033[1;33m{c}\033[m - \033[1;34m{item}\033[m')
        c += 1
    opc = leiaInt('\033[1;33mSua Opção: \033[m')
    return opc
