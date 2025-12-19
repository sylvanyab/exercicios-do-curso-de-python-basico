palavras = ('cachorro', 'musica', 'livro', 'computador', 'ventilador'
            , 'desenhar', 'caderno', 'caneta','tecnologia','humano', 
            'anormal', 'anime', 'biblia', 'devocional')

for palavra in palavras:
    print(f'\nNa palavra \033[1;33m{palavra.upper()}\033[m temos', end= ' ')
    for letra in palavra:
        if letra.lower() in 'aeiou':
            print(f'\033[1;36m{letra.upper()}\033[m', end=' ')
            