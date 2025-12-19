primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
decimo = primeiro + (10 - 1) * razao
for n in range(primeiro, decimo + razao, razao):
    print(n, end=' ')