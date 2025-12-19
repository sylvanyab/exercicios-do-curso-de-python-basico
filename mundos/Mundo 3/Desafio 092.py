from datetime import datetime
dados = dict()
ano_atual = datetime.now().year

dados['nome']= str(input('Nome: '))
nasc = int(input('Ano de nascimento: '))
dados['idade']= ano_atual - nasc
dados['ctps']= int(input('Carteira de trabalho [0 se não tiver]: '))

if dados['ctps'] != 0:
    dados['contratação'] = int(input('Ano de contratação: '))
    dados['salário'] = float(input('Salário: R$ '))
dados['aposentadoria'] = (35 - (ano_atual - dados['contratação'])) + dados['idade']
print()
print('--' * 25)
for k, v in dados.items():
    print(f'\033[1;33m{k}\033[m tem o valor \033[1;33m{v}\033[m')
