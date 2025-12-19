nome = str(input('Digite seu nome completo: ')).strip()
print('- Seu nome em maiúsculo: {}'.format(nome.upper()))
print('- Seu nome em minúsculo: {}'.format(nome.lower()))
print('- O seu nome completo possui {} letras.'.format(len(nome) - nome.count(' ')))

nome = nome.split()
print('- Seu primeiro nome possui {} letras.'.format(len(nome[0])))
