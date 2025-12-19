import random

a1 = input('Nome do primeiro aluno: ')
a2 = input('Nome do segundo aluno: ')
a3 = input('Nome do terceiro aluno: ')
a4 = input('Nome do quarto aluno: ')

alunos = [a1, a2, a3, a4]
random.shuffle(alunos)

print('A ordem de apresentação dos alunos será \n {}'.format(alunos))