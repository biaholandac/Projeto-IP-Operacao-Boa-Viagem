"""
perspectiva.py — CONVERTE "POSIÇÃO NO MAR" EM "POSIÇÃO NA TELA"
=================================================================
Aluna: Maria Lucia
"""

from src.nucleo.config import (
    NUM_FAIXAS,
    CENTRO_X,
    HORIZONTE_Y,
    JOGADOR_Y,
    DISTANCIA_FAIXAS,
    DISTANCIA_CAMERA,
    DISTANCIA_VISIVEL,
)


def escala(z):
    # Calcula o tamanho do objeto na tela dependendo da distancia (z).
    # Quando z = 0 (na linha do jogador), o resultado da 1.0 (tamanho normal).
    # O max evita que a conta de baixo zere ou fique negativa se o objeto ja passou.
    z = max(z, -DISTANCIA_CAMERA * 0.8)
    return DISTANCIA_CAMERA / (DISTANCIA_CAMERA + z)


def deslocamento_faixa(faixa):
    # Converte o numero da faixa (0, 1, 2) para (-1, 0, +1) em relacao ao meio da tela.
    # Assim fica facil saber se tem que puxar o desenho pra esquerda (-), manter no centro (0), direita (+)
    return faixa - (NUM_FAIXAS - 1) / 2


def projetar(faixa, z):
    # Transforma a posicao do objeto no mar (faixa e distancia z) na posicao real da tela (x, y)
    # tambem devolve a escala para redimensionar o desenho.
    s = escala(z)

    # No eixo X: sai do meio da tela e vai para a esquerda ou direita conforme chega perto
    x = CENTRO_X + deslocamento_faixa(faixa) * DISTANCIA_FAIXAS * s

    # No eixo Y: vai descendo da linha do horizonte ate a altura do jogador conforme se aproxima
    y = HORIZONTE_Y + (JOGADOR_Y - HORIZONTE_Y) * s

    return x, y, s


def esta_visivel(z):
    # Diz se o objeto deve aparecer na tela:
    # mostra desde um pouquinho antes do jogador (-2m) ate o limite de visao la na frente.
    return -2.0 < z < DISTANCIA_VISIVEL
