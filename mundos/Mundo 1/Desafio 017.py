import math

oposto = float(input('Comprimento do Cateto Oposto: ')) 
adj = float(input('Comprimento do Cateto Adjacente: '))

#modo 1
hipt = math.sqrt((oposto ** 2 + adj ** 2)) 

print('O comprimento da hipotenusa de um triângulo retângulo é {:.2f}'.format(hipt))



# Modo 2
'''hipt = math.hypot(oposto, adj)

print('O comprimento da hipotenusa de um triângulo retângulo é {}'.format(hipt))'''