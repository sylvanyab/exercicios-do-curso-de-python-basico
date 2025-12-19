turma = [] # todos os dados geral

while True:
    nome = str(input('Nome: '))
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media =  (nota1 + nota2) / 2
    turma.append([nome, [nota1, nota2], media])
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()
    if continuar == 'N':
        break
    
print('-=' * 20)
print(f'{"No.":<4}{"NOME":<10}{"MÉDIA":>8}')
print('--' * 20)
for p, n in enumerate(turma):
    print(f'{p:<4}{n[0]:<10}{n[2]:>8}')

while True:
    print('--' * 20)
    aluno = int(input('Mostrar notas de qual aluno? (999 interrompe) '))
    if aluno == 999:
        break
    if aluno <= len(turma) - 1:
        print(f'Notas de {turma[aluno][0]} são {turma[aluno][1]}')
print('...PROGRAMA FINALIZADO...')