mais18 = 0
homens = 0
mulheresmenos20 = 0
sexo = ''
while True:
    print('\033[1;30m==' * 15)
    print('\033[1;35m      Cadastre uma Pessoa      \033[m')
    print('\033[1;30m==\033[m' * 15)
    idade = int(input('Idade: '))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Sexo [F/M]: ')).strip().upper()[0]
    print('--' * 15)
    continuar = str(input('Deseja continuar cadastrando[S/N]? ')).strip().upper()[0]
    print('--' * 15)
    if idade >= 18:
        mais18 += 1
    if sexo == 'M':
        homens += 1
    if sexo == 'F':
        if idade < 20:
            mulheresmenos20 += 1
    if continuar == 'N':
        print('\033[1;31mEncerrado...\033[m')
        break
print()
print('\033[1;34m--- Estatísticas ---')
print(f'- Pessoas com mais de 18 anos: {mais18}')
print(f'- Homens cadastrados: {homens}')
print(f'- Mulheres com menos de 20 anos: {mulheresmenos20}')
    