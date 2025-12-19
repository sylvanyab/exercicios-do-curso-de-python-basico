jogador = dict()
jogadores = list()

while True:
    jogador.clear()
    golslist = []
    tot = 0
    jogador['nome'] = str(input('Nome do jogador: '))
    partidas = int(input(f'Quantas partidas o {jogador["nome"]} jogou? '))
    for p in range(0, partidas):
        gols = int(input(f'Quantos gols na partida {p}? '))
        tot += gols
        golslist.append(gols)
    jogador['gols'] = golslist[:]
    jogador['total'] = tot
    jogadores.append(jogador.copy())
    continuar = str(input('Deseja continuar? [S/N] ')).strip().upper()
    if continuar == 'N':
        break
print(jogadores)
print('==' * 30)
print(f'{"cod":^4}{"nome":<11}{"gols":<20}{"total":<15}')
print('--' * 25)
for p, j in enumerate(jogadores):
    print(f'{p:^4}{j["nome"]:<11}{str(j["gols"]):<20}{j["total"]:<15}')
    
while True:
    print('--' * 25)
    opc = int(input('Mostrar dados de qual jogador? (999 para encerrar) '))
    if opc == 999:
        break
    if opc <= len(jogadores) - 1:
        print(f'-- LEVANTAMENTO DO JOGADOR {jogadores[opc]["nome"]}:')
        for i, g in enumerate(jogadores[opc]['gols']):
            print(f'No jogo {i} fez {g} gols.')
    else:
        print(f'ERRO! Não existe jogador com código {opc}! Tente novamente')
print('...PROGRAMA FINALIZADO...')
