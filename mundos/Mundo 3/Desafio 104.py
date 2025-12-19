def leiaint(mensagem):
    while True:
        try:
            num = int(input(mensagem))
            return num
        except ValueError:
            print('ERRO: por favor, digite um número inteiro válido')
    
    
#Programa principal
n = leiaint('Digite um número: ')
print(f'Você acabou de digitar o número {n}')