"""
tubarao.py — O TUBARÃO QUE PERSEGUE O JOGADOR
===============================================
Dono: Luiza

Ideia: o tubarão não é um objeto "no mar à frente". Ele está ATRÁS do jogador.
Basta guardar UM número: self.distancia = quantos metros ele está atrás.

    - Se o jogador vai mais rápido que o tubarão, a distância aumenta.
    - Se o jogador vai mais devagar (piche!), a distância diminui.
    - Bater na boia: aproximar(...)   |  Coletar item: afastar(...)
    - distancia <= 0  -> pegou o jogador (cena de captura)

O que deve aparecer na tela:
    - Nos primeiros segundos: o tubarão INTEIRO (para o jogador saber que ele existe).
    - Depois: nada... até ele chegar perto. Aí aparece só a BARBATANA e toca a
      música de tensão.
"""

import math
import pygame

from config import *
from perspectiva import projetar
import recursos


class Tubarao:
    def __init__(self):
        #valores do config
        self.distancia = TUBARAO_DISTANCIA_INICIAL         # metros atrás do jogador
        self.tempo_em_jogo = 0.0     # segundos desde que a partida começou
        self.x_tela = 0.0             # x onde a barbatana é desenhada (segue o jogador)

        # Imagens "tubarao.png" e "barbatana.png" (carregar com recursos.py)
        self.imagem_corpo = None
        self.imagem_barbatana = None
        # TODO(Luiza): carregar as imagens.

    # ------------------------------------------------------------------
    # PERGUNTAS (outras partes do código usam)
    # ------------------------------------------------------------------
    def esta_perto(self):
        """True se a distância é menor que TUBARAO_DISTANCIA_PERIGO."""
        if self.distancia < TUBARAO_DISTANCIA_PERIGO:
            return True
        else:
            return False

    def pegou_jogador(self):
        """True se a distância chegou a 0."""
        if self.distancia <= 0:
            return True
        else:
            return False

    def esta_aparecendo(self):
        """True nos primeiros TUBARAO_TEMPO_APARICAO segundos da partida."""
        if self.tempo_em_jogo < TUBARAO_TEMPO_APARICAO:
            return True
        else:
            return False

    def proximidade(self):
        """Número de 0.0 (longe, no limite do perigo) a 1.0 (colado no jogador).
        Útil para a barbatana crescer conforme ele chega perto."""
        valor = 1 - self.distancia / TUBARAO_DISTANCIA_PERIGO
        return max(0.0, min(1.0, valor))

    # ------------------------------------------------------------------
    # AÇÕES
    # ------------------------------------------------------------------
    def aproximar(self, metros):
        """Diminui a distância (sem passar de 0)."""
        self.distancia = max(0, self.distancia - metros)

    def afastar(self, metros):
        """Aumenta a distância (sem passar de TUBARAO_DISTANCIA_MAXIMA)."""
        self.distancia = min(TUBARAO_DISTANCIA_MAXIMA, self.distancia + metros)

    # ------------------------------------------------------------------
    # ATUALIZAR
    # ------------------------------------------------------------------
    def atualizar(self, dt, jogador):
        """Um quadro do tubarão. Deve:
            1. somar dt em tempo_em_jogo
            2. mudar a distância pela diferença de velocidade:
               (jogador.velocidade() - TUBARAO_VELOCIDADE) * dt
            3. fazer x_tela seguir o x do jogador na tela
            4. chamar atualizar_musica()
        """
        # TODO(Luiza)
        pass

    def atualizar_musica(self):
        """Perto: tocar "tensao.ogg". Longe: tocar "tema.ogg" (use recursos.tocar_musica)."""
        # TODO(Luiza)
        pass

    # ------------------------------------------------------------------
    # DESENHAR
    # ------------------------------------------------------------------
    def desenhar(self, tela):
        """Aparecendo -> desenhar_corpo_inteiro; perto -> desenhar_barbatana;
        senão, não desenha nada."""
        # TODO(Luiza)
        pass

    def desenhar_corpo_inteiro(self, tela):
        """Aparição do início: o tubarão sobe atrás do jogador e depois afunda.
        Dica: math.sin() vai de 0 a 1 e volta a 0, bom para subir e descer."""
        # TODO(Luiza)
        pass

    def desenhar_barbatana(self, tela):
        """Só a barbatana, cada vez maior conforme ele se aproxima (use proximidade()).
        Sem imagem, um triângulo com pygame.draw.polygon serve."""
        # TODO(Luiza)
        pass
