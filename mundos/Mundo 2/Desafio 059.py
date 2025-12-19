from time import sleep
valor1 = int(input('1° valor: '))
valor2 = int(input('2° valor: '))
opc = 0
multi = 0
soma = 0

while opc != 5:
    print()
    print('\033[1;34m|  MENU DE OPÇÕES  |')
    print('''[1] Somar
[2] Multiplicar
[3] Maior
[4] Novos Números
[5] Sair do Programa
''')
    opc = int(input('Qual a opção escolhida?\033[m '))
    if opc == 1:
        soma = valor1 + valor2
        print(f'A soma dos valores {valor1} e {valor2} é igual à {soma}!')
    elif opc == 2:
        multi = valor1 * valor2
        print(f'O resualtado da multiplicação dos valores {valor1} e {valor2} é de {multi}!')
    elif opc == 3:
        if valor1 > valor2:
            print(f'Entre {valor1} e {valor2} o MAIOR valor é {valor1}')
        if valor2 > valor1:
            print(f'Entre {valor1} e {valor2} o MAIOR valor é {valor2}')
        if valor1 == valor2:
            print(f'Não há nenhum valor maior entre os dois números digitados!')
    elif opc == 4:
        print('Informe os novos valores desejados:')
        valor1 = int(input('1° Valor: '))
        valor2 = int(input('2° Valor: '))
    elif opc == 5:
        print('\033[1;30;47mPROGRAMA ENCERRADO...\033[m')
    elif opc > 5:
        print('\033[1;31mOPÇÃO INCORRETA! TENTE NOVAMENTE!\033[m')
    sleep(2)
        