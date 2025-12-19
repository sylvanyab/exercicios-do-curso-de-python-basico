salario = float(input('Valor do sálario atual?  R$'))

# salários superiores a 1250 aumento de 10%
if salario > 1250.00:
    novo_salario = salario + (salario * 10 / 100 )
    print('Seu salário era de R${:.2f} \nCom o aumento de 10% ele passa a ser de R${:.2f}'.format(salario, novo_salario))

# salário inferiores a ou iguais a  1250 aumento de 15%
if salario <= 1250.00:
    novo_salario = salario + (salario * 15 / 100)
    print('Seu salário era de R${:.2f} \nCom o  aumento de 15% ele passa a ser de R${:.2f}'.format(salario, novo_salario))

