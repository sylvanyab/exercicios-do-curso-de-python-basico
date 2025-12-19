peso = float(input('Qual é o seu peso?(kg) '))
altura = float(input('Qual é a sua altura?(m) '))
imc = peso / (altura * altura)
print()
print(f'Seu IMC é {imc:.1f}kg/m²')

if imc < 18.5:
    print('\033[1;31mVocê está ABAIXO DO PESO!\033[m')
elif imc >= 18.5 and imc <= 25:
    print ('\033[1;32mVocê está com o peso IDEAL!\033[m')
elif imc >= 25 and imc <= 30:
    print('\033[1;33mVocê está com SOBREPESO!\033[m')
elif imc >= 30 and imc <= 40:
    print('\033[1;33mVocê está com OBESIDADE!\033[m')
elif imc > 40:
    print('\033[1;31mVocê está com OBESIDADE MÓRBIDA!\033[m')
    
    
