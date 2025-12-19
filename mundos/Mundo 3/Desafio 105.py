def notas(*num, sit=False):
    """
    -> Função para analisar notas e situações de vários alunos.
    :param num: uma ou mais notas dos alunos (aceita várias)
    :param sit: valor opcional, indicando se deve ou não adicionar a situação da turma.
    :return: dicionário com várias informações sobre a situação da turma.
    """
    cont = 0
    aluno = {}
    s = sum(num)
    aluno['total'] = len(num)
    # maior e menor
    for n in num:
        if cont == 0:
            aluno['maior'] = n
            aluno['menor'] = n
        else:
            if n > aluno['maior']:
                aluno['maior'] = n
            if n < aluno['menor']:
                aluno['menor'] = n
        cont += 1
    aluno['média'] = s / len(num)
    # Mostra a situação
    if sit: 
        if aluno['média'] >= 7:
            aluno['situação'] = 'BOA'
        elif aluno['média'] >= 5:
            aluno['situação'] = 'RAZOÁVEL'
        else:
            aluno['situação'] = 'RUIM'
        
    return aluno 


#programa principal
resp = notas(5.5, 3.5, 10, 10, sit=True)
print(resp)
#help(notas)