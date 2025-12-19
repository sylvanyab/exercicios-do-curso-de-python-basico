nota1 = float(input('1° Nota: '))
nota2 = float(input('1° Nota: '))
media = (nota1 + nota2) / 2
print(f'Sua média foi {media:.1f}')


if media < 5.0:
    print('Você foi REPROVADO! Estude mais!')
    
elif media <= 6.9 and media >= 5.0 :
    print('Você está de RECUPERAÇÃO! Se dedique mais!')

elif media >= 7.0:
    print('PARABÉNS Você foi APROVADO! Continue dedicado aos estudos!')