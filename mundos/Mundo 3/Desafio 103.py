def ficha(nome='<desconhecido>', gols=0):
    print(f'O jogador \033[1;36m{nome}\033[m fez \033[1;36m{gols}\033[m gol(s) no campeonato.')
    

#programa principal
n = str(input('Nome do jogador: '))
g = str(input('Número de Gols: '))

if g.isnumeric():
    g = int(g)
else:
    g = 0
if n.strip() == '':
    ficha(gols=g)
else:
    ficha(n, g)
    
