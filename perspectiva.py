"""
perspectiva.py — CONVERTE "POSIÇÃO NO MAR" EM "POSIÇÃO NA TELA"
=================================================================
Dono: Lucia

O jogo é visto DE TRÁS do jogador, como um corredor que vai até o horizonte.
Coisas longe aparecem pequenas e perto do horizonte; coisas perto aparecem
grandes e embaixo na tela.

Cada objeto do mundo tem:
    - faixa: 0, 1 ou 2  (esquerda, meio, direita)
    - z: quantos METROS ele está à frente do jogador
         (z = 0 -> na altura do jogador; z = 50 -> lá longe; z < 0 -> já passou)

A função projetar(faixa, z) devolve (x, y, escala) para desenhar na tela.
Todo mundo que desenha algo no mar vai usar essa função.

Valores úteis em config.py: CENTRO_X, HORIZONTE_Y, JOGADOR_Y,
DISTANCIA_FAIXAS, DISTANCIA_CAMERA, DISTANCIA_VISIVEL.
Dica de pesquisa: "projeção em perspectiva", "ponto de fuga".
"""

from config import (NUM_FAIXAS, CENTRO_X, HORIZONTE_Y, JOGADOR_Y,
                    DISTANCIA_FAIXAS, DISTANCIA_CAMERA, DISTANCIA_VISIVEL)


def escala(z):
    """Quanto um objeto a 'z' metros deve ser aumentado/diminuído.

    Deve dar 1.0 na altura do jogador (z = 0) e ir diminuindo com a distância,
    chegando perto de 0 no horizonte. Cuidado para nunca dividir por zero.
    """
    # TODO(Lucia)
    return 1.0


def deslocamento_faixa(faixa):
    """Transforma a faixa 0, 1, 2 em -1, 0, +1 (esquerda, centro, direita).

    Deve aceitar números quebrados (ex.: 1.5), para animar a troca de faixa.
    """
    # TODO(Lucia)
    return 0


def projetar(faixa, z):
    """Recebe (faixa, z em metros) e devolve (x, y, escala) na tela.

    x, y = ponto onde o objeto "encosta" na água (a base dele).
    escala = multiplique o tamanho do desenho por esse número.
    Com z = 0, y deve ser JOGADOR_Y; bem longe, y chega perto de HORIZONTE_Y.
    """
    # TODO(Lucia)
    return CENTRO_X, JOGADOR_Y, 1.0


def esta_visivel(z):
    """True se um objeto a 'z' metros à frente deve ser desenhado
    (um pouco atrás do jogador até DISTANCIA_VISIVEL)."""
    # TODO(Lucia)
    return False
