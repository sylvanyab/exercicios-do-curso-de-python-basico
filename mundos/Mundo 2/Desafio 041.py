from datetime import date

ano = int(input('Informe o ano de nascimento: '))
ano_at  = date.today().year 
idade = ano_at - ano 
print(f'O atleta tem {idade} anos')
if idade <= 9:
    print('Esse atleta está na categoria: \033[1;33mMIRIM\033[m')
elif idade <= 14:
    print('Esse atleta está na categoria: \033[1;33mINFANTIL\033[m')
elif idade <= 19:
    print('Esse atleta está na categoria: \033[1;33mJUNIOR\033[m')
elif idade <= 20:
    print('Esse atleta está na categoria: \033[1;33mSÊNIOR\033[m')
elif idade > 20:
    print('Essee atleta está na categoria: \033[1;33mMASTER\033[m')

    