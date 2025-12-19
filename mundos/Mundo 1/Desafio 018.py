import math

angulo = float(input('Digite o ângulo: '))
seno = math.sin(math.radians(angulo))
print('O ângulo de {} tem SENO de {:.2f}'.format(angulo, seno))

cosseno = math.cos(math.radians(angulo))
print('O ângulo de {} tem o COSSENO de {:.2f}'.format(angulo, cosseno))

tangente = math.tan(math.radians(angulo))
print('O ângulo de {} term a TANGENTE de {:.2f}'.format(angulo, tangente))