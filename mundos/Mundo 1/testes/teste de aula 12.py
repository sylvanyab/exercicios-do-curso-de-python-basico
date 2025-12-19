nome = str(input('Qual é o seu nome? '))
if nome == 'Silvania':
    print('Que nome lindo!')
elif nome == 'Sophia' or nome == 'Enzo' or nome == 'zoe':
    print('Seu nome é bem popular no Brasil.')        
elif nome in 'Eliza Ayana Olivia Victorie':
    print('Belo nome feminino')
else:
    print('Seu nome é bem normal.')

print(f'Tenha um Bom Dia, {nome}!!!')
