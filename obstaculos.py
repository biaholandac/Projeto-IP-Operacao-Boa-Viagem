"""
obstaculos.py — O QUE ATRAPALHA O JOGADOR
===========================================
Dono: Integrante 5 (Mundo: obstáculos + fase)

    Boia  -> o ÚNICO obstáculo. Bater nela aproxima o tubarão.
             Se o jogador estiver MERGULHANDO, passa por baixo sem bater.
    Piche -> mancha de óleo. Encostar deixa o jogador lento por ~3 s.
             (para fugir: trocar de faixa)

O que JÁ FUNCIONA: as duas classes, batida na boia, mergulho por baixo, lentidão.
"""

import pygame

from config import *
from objeto_mar import ObjetoDoMar
from perspectiva import projetar
import recursos


class Obstaculo(ObjetoDoMar):
    """Classe-mãe dos obstáculos (hoje só tem dois, mas fica fácil criar mais)."""
    pass


class Boia(Obstaculo):
    tipo = "boia"
    cor = LARANJA
    nome_imagem = "boia.png"
    largura = 70
    altura = 60

    def __init__(self, faixa, metro):
        super().__init__(faixa, metro)   # chama o __init__ da classe-mãe
        self.atingida = False

    def ao_colidir(self, partida):
        if partida.jogador.mergulhando:
            return  # passou por baixo! nada acontece
        self.ativo = False        # não bate duas vezes na mesma boia
        self.atingida = True
        partida.bater_em_boia()
        recursos.tocar_som("boia.wav")

    def desenhar(self, tela, z):
        if self.imagem is not None:
            super().desenhar(tela, z)
            return
        # Placeholder: boia laranja com listra branca
        x, y, s = projetar(self.faixa, z)
        r = recursos.desenhar_sprite(tela, None, x, y, self.largura * s, self.altura * s, self.cor)
        faixa_branca = pygame.Rect(r.left, r.top + r.height // 3, r.width, max(1, r.height // 4))
        pygame.draw.rect(tela, BRANCO, faixa_branca)
        # TODO(Integrante 5 - Mundo): quando self.atingida for True, desenhar a boia
        #      "empurrada" para o lado ou balançando, para mostrar a batida.


class Piche(Obstaculo):
    tipo = "piche"
    cor = PRETO
    nome_imagem = "piche.png"
    largura = 120
    altura = 18

    def ao_colidir(self, partida):
        self.ativo = False
        partida.jogador.ativar_lentidao()
        recursos.tocar_som("piche.wav")

    def desenhar(self, tela, z):
        if self.imagem is not None:
            super().desenhar(tela, z)
            return
        # Placeholder: mancha preta achatada (elipse)
        x, y, s = projetar(self.faixa, z)
        mancha = pygame.Rect(0, 0, max(1, int(self.largura * s)), max(1, int(self.altura * s)))
        mancha.midbottom = (int(x), int(y))
        pygame.draw.ellipse(tela, self.cor, mancha)
        # TODO(Integrante 5 - Mundo): brilho/reflexo na mancha para parecer óleo.
