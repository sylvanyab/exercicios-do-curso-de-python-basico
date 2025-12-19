def voto(ano):
    
    from datetime import date
    idade = date.today().year - nasc
    print('--' * 15)
    print(f'Com {idade} anos: ', end='')
    if idade <= 16:
        return '\033[1;33mNÃO VOTA.\033[m'
    elif 18 <= idade <= 70:
        return '\033[1;31mVOTO OBRIGATÓRIO!\033[m!'
    elif idade < 18 or idade > 70:
        return '\033[1;32mVOTO OPCIONAL.\033[m'


#programa principal
nasc = int(input('Em que ano você nasceu? '))
print(voto(nasc))
