pessoas = {}
dados = []
soma = 0
while True:
    pessoas['nome'] = str(input('Nome: '))
    while True:
        pessoas['sexo'] = str(input('Sexo: [M/F] ')).strip().upper()
        if pessoas['sexo'] in 'MF':
            break
        print('ERRO! Por favor, digite apenas M ou F.')
    pessoas['idade'] = int(input('Idade: '))
    while True:
        continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()
        if continuar in 'SN':
            break
        print('ERRO! Responda apenas S ou N.')
    dados.append(pessoas.copy())
    if continuar == 'N':
        break
print(dados)
print()
print(f'- O grupo tem \033[1;33m{len(dados)}\033[m pessoas.')

for p in dados:
    soma += p['idade']
media = soma / len(dados)    
print(f'- A média de idade é de \033[1;33m{media:.2f}\033[m anos')
print(f'- As mulheres cadastradas foram: ', end='')
for p in dados:
    if p['sexo'] == 'F':
        print(f'\033[1;31m{p["nome"]}\033[m', end=' ')
print(f'\n- Lista das pessoas que estão acima da média:')

for p in dados:
    if p['idade'] >= media:
        print('  ', end='')
        for k, v in p.items():
            print(f'{k} = {v}; ', end='')
        print()
print('<< ENCERRADO >>')