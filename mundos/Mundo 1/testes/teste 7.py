n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))

a = n1 + n2
s = n1 - n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
p = n1 ** n2
print('A soma é {}, a subtração é {}, o produto é {}'.format(a, s, m), end=' ')
print('Divisão {}, \n a divisão inteira {}, e a potência {}.'.format(d, di, p))
