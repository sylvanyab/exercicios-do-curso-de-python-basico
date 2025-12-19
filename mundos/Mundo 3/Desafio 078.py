valores = list()

for num in range(0, 5):
    valores.append(int(input(f'Digite um valor para a posição {num}: ')))
print()
print(f'Você digitou os valores {valores}')

menor = min(valores)
maior = max(valores)

print(f'O maior valor digitado foi {max(valores)} nas posições ', end='')

for p, n in enumerate(valores):
    if n == maior:
        print(f'\033[1;32m{p}...\033[m', end='')


print(f'\nO menor valor digitado foi {min(valores)} nas posições ', end='')

for p, n in enumerate(valores):
    if n == menor:
        print(f'\033[1;36m{p}...\033[m', end='')