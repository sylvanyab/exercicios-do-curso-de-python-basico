from datetime import date
ano = date.today().year
totmenor = 0
totmaior = 0

for pessoa in range(1,8):
    nascimento = int(input(f'Digite o ano de nascimento da {pessoa}° Pessoa: '))
    idade = ano - nascimento
    if idade < 21:
        totmenor += 1
    elif idade >= 21:
        totmaior += 1 
print(f'{totmenor} Pessoas são menores de idade')
print(f'{totmaior} Pessoas são maiores de idade')
