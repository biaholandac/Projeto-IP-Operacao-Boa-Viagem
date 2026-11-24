"""
cenas_tubarao.py — CENA DE CAPTURA (derrota) e CENA DE VITÓRIA
=================================================================
Dono: Integrante 3 (Tubarão)

As duas cenas têm o tubarão como estrela, por isso ficam com o dono do tubarão:
    TelaCaptura -> o tubarão encostou no jogador (derrota)
    TelaVitoria -> mar limpo, o tubarão vai embora comendo peixes (vitória)

São telas como as de telas.py (herdam de Tela), com os mesmos 4 métodos.
O que JÁ FUNCIONA: versão simples das duas cenas, com textos e animação básica.
"""

import math
import pygame

from config import *
from telas import Tela, texto_centralizado, apertou
import recursos


class TelaCaptura(Tela):
    def ao_entrar(self):
        super().ao_entrar()
        recursos.parar_musica()
        recursos.tocar_som("mordida.wav")

    def lidar_evento(self, evento):
        if self.tempo < 1.0:
            return  # espera a animação um pouco antes de aceitar teclas
        if apertou(evento, pygame.K_RETURN, pygame.K_SPACE):
            self.jogo.mudar_estado("menu")
        elif apertou(evento, pygame.K_r):
            self.jogo.mudar_estado("intro")

    def desenhar(self, tela):
        tela.fill(AZUL_MAR_FUNDO)

        # Animação simples: a "boca" do tubarão sobe e fecha (dois triângulos)
        t = min(1.0, self.tempo / 0.8)          # 0 -> 1 em 0.8 segundo
        abertura = 160 * (1 - t)                 # a boca vai fechando
        topo = ALTURA - 420 * t                  # e subindo
        pygame.draw.polygon(tela, CINZA, [(150, topo - abertura), (LARGURA - 150, topo - abertura),
                                          (CENTRO_X, topo + 120 - abertura)])
        pygame.draw.polygon(tela, CINZA, [(150, topo + 260 + abertura), (LARGURA - 150, topo + 260 + abertura),
                                          (CENTRO_X, topo + 140 + abertura)])

        if self.tempo > 1.0:
            texto_centralizado(tela, "O tubarão te pegou!", 64, 120, VERMELHO)
            texto_centralizado(tela, f"Pontos: {self.jogo.partida.pontos}", 34, 180, AMARELO)
            texto_centralizado(tela, "R = tentar de novo    ENTER = menu", 30, 560)
        # TODO(Integrante 3 - Tubarão): trocar pelos sprites de captura do
        #      Integrante 1 (vários quadros: carregue "captura_1.png", "captura_2.png"...
        #      e escolha o quadro com int(self.tempo * 8)).


class TelaVitoria(Tela):
    def ao_entrar(self):
        super().ao_entrar()
        recursos.tocar_musica("vitoria.ogg")
        # Peixes da cena: (x, y, velocidade). Ficam numa lista para o tubarão "comer".
        self.peixes = [[200 + i * 130, 330 + (i % 2) * 60, 40 + i * 5] for i in range(6)]

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN, pygame.K_SPACE):
            self.jogo.mudar_estado("menu")

    def atualizar(self, dt):
        super().atualizar(dt)
        for peixe in self.peixes:
            peixe[0] += peixe[2] * dt   # peixes nadam para a direita
            if peixe[0] > LARGURA + 20:
                peixe[0] = -20
        # TODO(Integrante 3 - Tubarão): fazer o tubarão nadar atrás dos peixes e,
        #      quando encostar num, remover da lista (self.peixes.remove(peixe)).

    def desenhar(self, tela):
        tela.fill((40, 160, 200))   # mar limpinho!
        for x, y, _ in self.peixes:
            pygame.draw.ellipse(tela, LARANJA, (x - 15, y - 8, 30, 16))
            pygame.draw.polygon(tela, LARANJA, [(x - 15, y), (x - 27, y - 9), (x - 27, y + 9)])

        # Tubarão nadando de um lado para o outro (placeholder)
        x = CENTRO_X + math.sin(self.tempo) * 250
        pygame.draw.ellipse(tela, CINZA, (x - 90, 440, 180, 60))

        texto_centralizado(tela, "Você salvou o mar de Boa Viagem!", 54, 120, AMARELO)
        texto_centralizado(tela, "O tubarão desistiu de você e foi comer peixes.", 30, 175, BRANCO)
        texto_centralizado(tela, f"Pontos: {self.jogo.partida.pontos}", 40, 240, BRANCO)
        texto_centralizado(tela, "ENTER = menu", 30, 560)
