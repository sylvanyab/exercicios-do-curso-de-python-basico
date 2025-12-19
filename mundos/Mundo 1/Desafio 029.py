velocidade = float(input('O carro está em quantos Km? '))
if velocidade > 80:
    print('Você foi multado porque ultrapassou o limite permitido de 80km/h')
    multa = (velocidade - 80) * 7 
    print('E deve pagar uma multa de R${:.2f}'.format(multa))
else:
    print('Você está andadando dentro do limite permitido. TENHA UM BOM DIA!') 
 
 
#print('A velocidada do carro está em {:.1f}km/h'.format(velocidade))
