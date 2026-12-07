"""
fase_dados.py — O MAPA DA FASE (onde fica cada coisa)
=======================================================
Dono: João  — NÃO precisa programar, só escrever números!

Este arquivo é só uma LISTA DE POSIÇÕES. Cada item é um par (faixa, metro):
    faixa: 0 = esquerda, 1 = meio, 2 = direita
    metro: a que distância do início da fase o objeto fica

Exemplo: (2, 150) = um objeto na faixa da direita, a 150 metros do início.

O jogador anda ~12 metros por segundo (VELOCIDADE_NORMAL em config.py), então:
    metro 120 ≈ 10 segundos de jogo  |  metro 1200 ≈ 100 segundos

Dicas de design:
    - Coloque mais latas e sacos do que a meta (6 + 6), para o jogador poder errar.
    - Deixe pelo menos ~40 metros entre coisas na MESMA faixa (dá tempo de reagir).
    - Os itens devem ficar bem espaçados ao longo da pista (posições fixas).
    - Uma boia logo antes de um item obriga o jogador a mergulhar ou desviar.
    - Piche perto de uma garrafa cria uma escolha: arriscar ou não?

Depois de mudar, rode "python3 testes/testar.py": ele avisa se alguma faixa
não existe, se algo ficou fora da pista ou se dois objetos ficaram grudados.
"""

# Comprimento total da pista, em metros. Chegar aqui sem a meta = fase falhou.
COMPRIMENTO = 1500

LATAS = [
    (1, 70),
    (2, 150),
    (2, 305),
    (2, 435),
    (1, 585),
    (0, 700),
    (0, 885),
    (1, 975),
    (1, 1125),
    (2, 1245),
    (0, 1320),
]

SACOS = [
    (0, 110),
    (1, 235),
    (0, 350),
    (0, 505),
    (2, 645),
    (1, 775),
    (2, 900),
    (2, 1055),
    (0, 1185),
    (1, 1305),
    (2, 1385),
]

GARRAFAS = [
    (0, 265),
    (2, 760),
    (0, 1035),
    (1, 1260),
]   # turbo

BOIAS = [
    (1, 190),
    (2, 390),
    (1, 540),
    (2, 600),
    (1, 730),
    (0, 840),
    (1, 930),
    (2, 1010),
    (1, 1080),
    (0, 1140),
    (2, 1200),
    (0, 1275),
    (2, 1340),
]

PICHES = [
    (0, 220),
    (1, 470),
    (0, 660),
    (2, 815),
    (0, 990),
    (2, 1110),
    (1, 1215),
]     # lentidão
