numero = int(input('Digite um número para ver sua tabuada: '))
print(f'\033[1;32;41m------ Tabuada do {numero} ------\033[m')
print()
for numeros in range(0,10+1):
    print(f'\033[1;32m{numero} x {numeros:2} = \033[1;31m{numero*numeros}\033[m')

