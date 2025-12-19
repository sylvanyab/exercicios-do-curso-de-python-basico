from datetime import date 
nascimento = int(input('Em qual ano você nasceu? '))
sexo = str(input('Qual é o seu sexo? F ou M: ')).upper()
ano_atual = date.today().year
idade = ano_atual - nascimento
if sexo == 'M':
    print(f'Quem nasceu em {nascimento} tem {idade} anos em {ano_atual}')
    print()
    if idade < 18:
       prazo = 18 - idade
       ano = ano_atual + prazo
       print(f'\033[1;36mFaltam ainda, {prazo} ano(s) para o alistamento!')
       print(f'Seu alistamento será em {ano}\033[m')
    elif idade == 18:
        print('\033[1;32mJá está na hora de você se alistar!\033[m')
    elif idade > 18:
        prazo = idade -18
        ano = ano_atual - prazo
        print(f'\033[1;31mVocê já deveria ter se alistado à {prazo} ano(s)!')
        print(f'Seu alistamento foi em {ano}\033[m')
elif sexo == 'F':
    print('Você não precisa fazer o alistamento militar obrigatório!')