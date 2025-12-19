cidade = str(input('Digite o nome de uma cidade: ')).strip()
cidade = cidade.upper()

print('O nome da cidade possui SANTO no início? {}'.format(cidade[:5] == 'SANTO'))