estado = dict()
brasil = list()
for c in range(0, 3):
    estado['uf'] = str(input('Unidade Federativa: '))
    estado['sigla'] = str(input('Sigla do Estado: '))
    brasil.append(estado.copy())
print(estado)
'''for e in brasil:
    for v in e.values():
        print(v, end=' ')
    print()'''
# dicionários com listas
'''brasil = []
estado1 = {'uf':'Rio de Janeiro','sigla':'RJ'}
estado2 = {'uf': 'São paulo', 'sigla':'SP'}
brasil.extend([estado1, estado2]) #adicinar elementos de uma vez
print(brasil[0]['uf'])'''


#pessoas = {'nome':'Killian', 'sexo':'M', 'idade': 21}
#pessoas['peso'] = '70.98' # ADICIONAR NOVOS ELEMENTOS(SEM O 'APPEND')
#pessoas['nome'] = 'Arturo' # MODIFICAR ELEMENTOS
#del pessoas['sexo'] # apagar elementos


'''for k, v in pessoas.items(): # com items é necessário as duas váriaveis
    print(f'{k} = {v}') # é como o enumerate para o dicionários'''

# PARA CADA VALOR EM CHAVES
'''for k in pessoas.values():
    print(k)'''

#PARA CADA CHAVE
'''for k in pessoas.keys():
    print(k)'''

#print(pessoas.items()) - MOSTRA AS CHAVES E OS VALORES

#print(pessoas.values()) - MOSTRA TODOS OS VALORES

#print(pessoas.keys()) - MOSTRAR TODAS AS CHAVES

# - PRINT FORMATADO
#print(f'O {pessoas["nome"]} tem {pessoas["idade"]} anos.')
