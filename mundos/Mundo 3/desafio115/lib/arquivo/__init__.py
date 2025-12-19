def linha(tam=35):
    return '-' * tam


def titulo(msg):
    print(linha())
    print(msg.center(35))
    print(linha())


def arquivoExiste(nome):
    try:
        a = open(nome, 'rt') # OPEN = Abrir | 'rt' = ler arquivo de texto
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True


def criarArquivo(nome):
    try:
        a = open(nome, 'wt+') # wt -> escrever um arquivo de texto | e o '+' -> cria o arquivo se ele não existir
        a.close()
    except:
        print('Houve um ERRO na criação do arquivo!')
    else:
        print(f'Arquivo {nome} Criado com sucesso!')
        

def lerArquivo(nome):
    try:
        a = open(nome, 'rt')
    except:
        print('Erro ao ler arquivo!')
    else:
        titulo('PESSOAS CADASTRADAS')
        for linha in a:
            dado = linha.split(';')
            dado[1] = dado[1].replace('\n', '')
            print(f'{dado[0]:<25}{dado[1]:>3} anos')
    finally:
        a.close()
        

def cadastrar(arq, nome='desconhecido', idade=0):
    try:
        a = open(arq, 'at') # 'a' -> adicionar coisas no arquivo (de texto no caso)
    except:
        print('Houve um ERRO na abertura jdo arquivo!')
    else:
        try:
            a.write(f'{nome};{idade}\n')
        except:
            print('Houve um ERRO na hora de escrever os dados!')
        else:
            print(f'Novo registro de {nome} adicionado!')
            a.close()
            

