pessoa = ('Silvania', 20, 'F', 62.70)
print(pessoa )


'''a = (2, 5, 4)
b = (5, 8, 1, 2)
# para juntar uma tupla na outra, e criar uma nova
c = b + a
print(c)'''



# mostra o indice da primeira ocorrência, da pra colocar a partir de qual possição você quer começar
'''print(c.index(8))'''

# Quantas vezes aparece tal número na tupla 
'''print(c.count(2))'''




'''lanche =  ('Hambúrguer', 'Suco', 'Pizza', 'Pudim', 'Batata frita')'''

#Mostrar a tupla em ordem
'''print(sorted(lanche))'''

# --- PRIMERA SOLUÇÃO ---
# Dessa forma é possível pegar a posição de cada elemento
'''for cont in range(0, len(lanche)):
    print(f'Eu vou comer {lanche[cont]} na posição {cont}')''' 

# quantidade de elementos da tupla
'''print(len(lanche))'''


# --- SEGUNDA SOLUÇÃO ---
# Dessa forma não é possível pegar a posição dos elementos
'''for comida in lanche:
    print(f'Eu vou comer {comida}')
print('Comi pra caramba!')'''

# - como pegar a posição com a segunda solução
'''for pos, comida in enumerate(lanche):
    print(f'Eu vou comer {comida} na posição {pos}')'''