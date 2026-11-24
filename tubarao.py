"""
tubarao.py — O TUBARÃO QUE PERSEGUE O JOGADOR
===============================================
Dono: Integrante 3 (Tubarão)

Ideia: o tubarão não é um objeto "no mar à frente". Ele está ATRÁS do jogador.
Guardamos só UM número: self.distancia = quantos metros ele está atrás.

    - Se o jogador vai mais rápido que o tubarão, a distância aumenta.
    - Se o jogador vai mais devagar (piche!), a distância diminui.
    - Bater na boia: aproximar(...)   |  Coletar item: afastar(...)
    - distancia <= 0  -> pegou o jogador (cena de captura)

O que aparece na tela:
    - Nos primeiros segundos: o tubarão INTEIRO (para o jogador saber que ele existe).
    - Depois: nada... até ele chegar perto. Aí aparece só a BARBATANA e toca a
      música de tensão.

O que JÁ FUNCIONA: distância, aproximar/afastar, aparecer no início, barbatana
simples, troca de música normal <-> tensão.
"""

import math
import pygame

from config import *
from perspectiva import projetar
import recursos


class Tubarao:
    def __init__(self):
        self.distancia = TUBARAO_DISTANCIA_INICIAL
        self.tempo_em_jogo = 0.0     # segundos desde que a partida começou
        self.x_tela = CENTRO_X       # x onde a barbatana é desenhada (segue o jogador)

        self.imagem_corpo = recursos.carregar_imagem("tubarao.png")
        self.imagem_barbatana = recursos.carregar_imagem("barbatana.png")

    # ------------------------------------------------------------------
    # PERGUNTAS (outras partes do código usam)
    # ------------------------------------------------------------------
    def esta_perto(self):
        return self.distancia < TUBARAO_DISTANCIA_PERIGO

    def pegou_jogador(self):
        return self.distancia <= 0

    def esta_aparecendo(self):
        """True nos primeiros segundos da partida (tubarão inteiro na tela)."""
        return self.tempo_em_jogo < TUBARAO_TEMPO_APARICAO

    def proximidade(self):
        """0.0 = longe (no limite do perigo) ... 1.0 = colado no jogador."""
        p = 1 - self.distancia / TUBARAO_DISTANCIA_PERIGO
        return max(0.0, min(1.0, p))

    # ------------------------------------------------------------------
    # AÇÕES
    # ------------------------------------------------------------------
    def aproximar(self, metros):
        self.distancia = max(0.0, self.distancia - metros)

    def afastar(self, metros):
        self.distancia = min(TUBARAO_DISTANCIA_MAXIMA, self.distancia + metros)

    # ------------------------------------------------------------------
    # ATUALIZAR
    # ------------------------------------------------------------------
    def atualizar(self, dt, jogador):
        self.tempo_em_jogo += dt

        # Diferença de velocidade muda a distância
        self.distancia += (jogador.velocidade() - TUBARAO_VELOCIDADE) * dt
        self.distancia = max(0.0, min(TUBARAO_DISTANCIA_MAXIMA, self.distancia))

        # A barbatana segue o jogador "com atraso" (fica mais natural)
        x_jogador, _, _ = projetar(jogador.posicao_visual, 0)
        self.x_tela += (x_jogador - self.x_tela) * min(1.0, 3 * dt)

        self.atualizar_musica()

    def atualizar_musica(self):
        if self.esta_perto():
            recursos.tocar_musica("tensao.ogg")
        else:
            recursos.tocar_musica("tema.ogg")

    # ------------------------------------------------------------------
    # DESENHAR
    # ------------------------------------------------------------------
    def desenhar(self, tela):
        if self.esta_aparecendo():
            self.desenhar_corpo_inteiro(tela)
        elif self.esta_perto():
            self.desenhar_barbatana(tela)

    def desenhar_corpo_inteiro(self, tela):
        """Aparição do início: o tubarão sobe atrás do jogador e depois afunda."""
        # t vai de 0 a 1 durante a aparição; sin(t*pi) sobe e desce
        t = self.tempo_em_jogo / TUBARAO_TEMPO_APARICAO
        subida = math.sin(t * math.pi)
        y = ALTURA + 60 - 100 * subida

        if self.imagem_corpo is not None:
            recursos.desenhar_sprite(tela, self.imagem_corpo, self.x_tela, y, 260, 120, CINZA)
        else:
            corpo = pygame.Rect(0, 0, 260, 90)
            corpo.midbottom = (int(self.x_tela), int(y))
            pygame.draw.ellipse(tela, CINZA, corpo)
            pygame.draw.circle(tela, PRETO, (corpo.right - 40, corpo.centery - 10), 6)  # olho
            self._triangulo_barbatana(tela, self.x_tela, corpo.top + 10, 70)
        # TODO(Integrante 3 - Tubarão): deixar essa aparição mais dramática
        #      (sprite, som de "splash" no começo, espuma ao redor).

    def desenhar_barbatana(self, tela):
        """Só a barbatana, cada vez maior e mais alta conforme ele se aproxima."""
        p = self.proximidade()
        altura = 30 + 60 * p
        y_base = ALTURA + 10 - 70 * p
        if self.imagem_barbatana is not None:
            recursos.desenhar_sprite(tela, self.imagem_barbatana, self.x_tela, y_base,
                                     altura * 0.8, altura, CINZA)
        else:
            self._triangulo_barbatana(tela, self.x_tela, y_base, altura)
        # TODO(Integrante 3 - Tubarão): fazer a barbatana "zigue-zaguear"
        #      (dica: somar math.sin(self.tempo_em_jogo * 4) * 30 ao x).
        # TODO(Integrante 3 - Tubarão): desenhar um rastro de espuma atrás dela.

    def _triangulo_barbatana(self, tela, x, y_base, altura):
        pontos = [(x - altura * 0.35, y_base), (x + altura * 0.4, y_base), (x + altura * 0.1, y_base - altura)]
        pygame.draw.polygon(tela, CINZA_ESCURO, pontos)
