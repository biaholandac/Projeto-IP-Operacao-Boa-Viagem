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

# TODO(João): preencher cada lista com pares (faixa, metro), separados por vírgula.
# Exemplo de como fica:
#     LATAS = [
#         (0, 60),
#         (2, 230),
#     ]

LATAS = []

SACOS = []

GARRAFAS = []   # turbo

BOIAS = []

PICHES = []     # lentidão
