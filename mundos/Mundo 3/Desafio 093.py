jogador = dict()
golslist = list()

jogador['nome'] = str(input('Nome do Jogador: '))
partidas = int(input(f'Quantas partidas {jogador["nome"]} jogou: '))
for p in range(0, partidas):
    gols = int(input(f'Quantos gols na partida {p}? '))
    golslist.append(gols)
jogador['gols'] = golslist[:]
jogador['total'] = sum(jogador['gols'])
print('-=' * 30)
print(jogador)

print('-=' * 30)
for k, v in jogador.items():
    print(f'O campo {k} tem o valor {v}.')
print('-=' * 30)

print(f'O jogador {jogador["nome"]} Jogou {len(jogador["gols"])} partidas.')
for i, g in enumerate(jogador['gols']):
    print(f'  => Na partida {i}, fez {g} gols.')
print(f'Foi um total de {jogador["total"]} gols.')