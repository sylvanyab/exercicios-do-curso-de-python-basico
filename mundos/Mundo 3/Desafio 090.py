aluno = dict()
aluno['nome'] = str(input('Nome do aluno: '))
aluno['média'] = float(input(f'Média de {aluno["nome"]}: '))
if aluno['média'] >= 7:
    aluno['situação'] = 'Aprovado'
elif 5 <= aluno['média'] < 7:
    aluno['situação'] = 'Recuperação'
else:
    aluno['situação'] = 'Reprovado'

print(f'- Nome do aluno é {aluno["nome"]}')
print(f'- Média é igual a {aluno["média"]}')
print(f'- Situação é igual a {aluno["situação"]}')


'''for k, v in aluno.items():
    print(f' - {k} é igual a {v}')'''