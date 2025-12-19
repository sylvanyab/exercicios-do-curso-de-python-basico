from lib.interface import *
from lib.arquivo import *
from time import sleep

arq = 'cursoemvideo.txt'
# se o arquivo não existir criar um 
if not arquivoExiste(arq):
    criarArquivo(arq)


while True:
    resposta = menu(['Ver pessoas cadastradas', 'Cadastrar nova Pessoa', 'Sair do Sistema'])
    if resposta == 1:
        #opção de listar o conteúdo de um arquivo!
        lerArquivo(arq)
    elif resposta == 2:
        # opção de cadastrar uma nova pessoa.
        titulo('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = leiaInt('Idade: ')
        cadastrar(arq, nome, idade)
    elif resposta == 3:
        #sair do sistema.
        titulo('PROGRAMA ENCERRADO...')
        break
    else:
        # Digitou uma opção errado o menu.
       print('\033[1;31mERRO! Digite uma opção válida!\033[m')
    sleep(2)