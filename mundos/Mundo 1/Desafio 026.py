frase = str(input('Digite algo:')).strip()
frase = frase.upper()

# Quantas vezes aparece a letra A

print('- A letra "A" aparece {} vezes na frase,'.format(frase.count('A')))
print('e ela aparece pela primeira vez na {} posição,'.format(frase.find('A') + 1))
print('e pela ultima vez na posição {}' .format(frase.rfind('A') + 1))