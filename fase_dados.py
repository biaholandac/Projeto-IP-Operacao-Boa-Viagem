"""
fase_dados.py — O MAPA DA FASE (onde fica cada coisa)
=======================================================
Dono: Integrante 1 (Arte + som + design da fase)  — NÃO precisa programar!

Este arquivo é só uma LISTA DE POSIÇÕES. Cada item é um par (faixa, metro):
    faixa: 0 = esquerda, 1 = meio, 2 = direita
    metro: a que distância do início da fase o objeto fica

O jogador anda ~12 metros por segundo, então:
    metro 120 ≈ 10 segundos de jogo  |  metro 1200 ≈ 100 segundos

Para mudar a fase: troque os números, salve e rode "python main.py".
Depois rode "python testes/testar.py" — ele avisa se dois objetos ficaram
grudados na mesma faixa ou se não há latas/sacos suficientes para a meta.

Dicas de design:
    - Tem mais latas e sacos do que a meta (6 + 6), para o jogador poder errar alguns.
    - Deixe pelo menos ~40 metros entre coisas na MESMA faixa (dá tempo de reagir).
    - Uma boia logo antes de um item obriga o jogador a mergulhar ou desviar.
    - Piche perto de uma garrafa cria uma escolha: arriscar ou não?
"""

# Comprimento total da pista. Chegar aqui sem a meta = fase falhou.
COMPRIMENTO = 1500

LATAS = [
    (0, 60),
    (2, 230),
    (1, 400),
    (0, 570),
    (2, 740),
    (1, 910),
    (0, 1080),
    (2, 1250),
]

SACOS = [
    (2, 140),
    (0, 310),
    (1, 480),
    (2, 650),
    (0, 820),
    (1, 990),
    (2, 1160),
    (0, 1330),
]

GARRAFAS = [   # turbo
    (1, 270),
    (0, 700),
    (2, 1020),
    (1, 1300),
]

BOIAS = [
    (1, 100),
    (0, 190),
    (2, 360),
    (1, 530),
    (0, 610),
    (2, 870),
    (1, 1120),
    (0, 1210),
    (2, 1380),
]

PICHES = [     # lentidão
    (0, 450),
    (2, 590),
    (1, 780),
    (0, 1040),
]
