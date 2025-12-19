primeiro = int(input('1° termo da PA: '))
razao = int(input('Razão da PA: '))
termo = primeiro
c= 1
total = 0
mais = 10
while mais != 0:
    total += mais
    while c <= total:
        print(f'{termo} → ', end='')
        termo = termo + razao
        c += 1 
    print('PAUSA')
    mais = int(input('Quantos termos você que mostras a mais? '))
print(f'Progressão finalizada com {total} termos mostrados')