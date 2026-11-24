"""
perspectiva.py — CONVERTE "POSIÇÃO NO MAR" EM "POSIÇÃO NA TELA"
=================================================================
Dono: Integrante 5 (Mundo: obstáculos + fase)   — já está pronto, só ajuste se precisar

O jogo é visto DE TRÁS do jogador, como se fosse um corredor que vai até o
horizonte. Coisas longe aparecem pequenas e perto do horizonte; coisas perto
aparecem grandes e embaixo na tela.

Para isso, cada objeto do mundo tem:
    - faixa: 0, 1 ou 2  (esquerda, meio, direita)
    - z: quantos METROS ele está à frente do jogador
         (z = 0 -> na altura do jogador; z = 50 -> lá longe; z < 0 -> já passou)

A função projetar(faixa, z) devolve (x, y, escala) para desenhar na tela.
Todo mundo que desenha algo no mar usa essa função — ninguém precisa entender a
matemática para usar. :)
"""

from config import (NUM_FAIXAS, CENTRO_X, HORIZONTE_Y, JOGADOR_Y,
                    DISTANCIA_FAIXAS, DISTANCIA_CAMERA, DISTANCIA_VISIVEL)


def escala(z):
    """Quanto um objeto a 'z' metros deve ser aumentado/diminuído.

    escala = 1.0 na altura do jogador (z = 0), e vai diminuindo com a distância.
    É a fórmula clássica de perspectiva: câmera / (câmera + distância).
    """
    # Evita dividir por zero (ou por número negativo) se algo ficar atrás da câmera
    z = max(z, -DISTANCIA_CAMERA * 0.8)
    return DISTANCIA_CAMERA / (DISTANCIA_CAMERA + z)


def deslocamento_faixa(faixa):
    """Transforma a faixa 0, 1, 2 em -1, 0, +1 (esquerda, centro, direita).

    Aceita números quebrados (ex.: 1.5) para animar a troca de faixa.
    """
    return faixa - (NUM_FAIXAS - 1) / 2


def projetar(faixa, z):
    """Recebe (faixa, z em metros) e devolve (x, y, escala) na tela.

    x, y = ponto onde o objeto "encosta" na água (a base dele).
    escala = multiplique o tamanho do desenho por esse número.
    """
    s = escala(z)
    x = CENTRO_X + deslocamento_faixa(faixa) * DISTANCIA_FAIXAS * s
    y = HORIZONTE_Y + (JOGADOR_Y - HORIZONTE_Y) * s
    return x, y, s


def esta_visivel(z):
    """True se um objeto a 'z' metros à frente deve ser desenhado."""
    return -2.0 < z < DISTANCIA_VISIVEL
