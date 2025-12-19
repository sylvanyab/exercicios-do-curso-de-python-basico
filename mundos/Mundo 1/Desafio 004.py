palavra = input('Digite algo: ')

#tipo do dado
print('O tipo primitivo desse valor é {}'.format(type(palavra)))

# só tem espaços
print('Só tem espaços? {} '.format(palavra.isspace()))

# é um número
print('É um número? {}'.format(palavra.isnumeric()))

# é alfabetico
print('É alfabético? {}'.format(palavra.isalpha()))


# é alfanumérico
print('É alfanumérico? {}'.format(palavra.isalnum()))


# está em maiúscula
print('Está em maiúscula? {}'.format(palavra.isupper()))

# está em minúscula
print('Está em minúsculo? {}'.format(palavra.islower()))

# Está capitalizada
print('Está capitalizada {}'.format(palavra.istitle()))
