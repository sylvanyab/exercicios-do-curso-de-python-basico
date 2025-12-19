sexo = str(input('Qual é o seu sexo [M/F]: ')).upper().strip()
while sexo != 'F' and sexo != 'M':
    print('Está incorreto! tente novamente')
    sexo = str(input('Qual é o seu sexo [M/F]: ')).upper().strip()
print('Dado registrado com sucesso!')