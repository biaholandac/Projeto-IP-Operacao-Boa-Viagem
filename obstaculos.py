"""
obstaculos.py — O QUE ATRAPALHA O JOGADOR
===========================================
Dono: Maria Lucia

    Boia  -> o ÚNICO obstáculo. Bater nela aproxima o tubarão.
             Se o jogador estiver MERGULHANDO, passa por baixo sem bater.
    Piche -> mancha de óleo. Encostar deixa o jogador lento por alguns segundos.
             (para fugir: trocar de faixa)

As duas herdam de Obstaculo, que herda de ObjetoDoMar (ver objeto_mar.py).
"""

import pygame

from config import *
from objeto_mar import ObjetoDoMar
from perspectiva import projetar
import recursos

import math 


class Obstaculo(ObjetoDoMar):
    """Classe-mãe dos obstáculos (fica fácil criar outros depois)."""
    pass


class Boia(Obstaculo):
    tipo = "boia"
    cor = LARANJA
    nome_imagem = "boia.png"
    largura = 70
    altura = 60

    def __init__(self, faixa, metro):
        super().__init__(faixa, metro)   # chama o __init__ da classe-mãe
        # Guarda se o jogador já bateu nessa boia para ativar o efeito dela balançando
        self.atingida = False
        self.hora_batida = 0.0

    def ao_colidir(self, partida):
        """Se partida.jogador.mergulhando: não acontece nada (passou por baixo).
        Senão: desativar a boia (para não bater duas vezes), marcar atingida,
        chamar partida.bater_em_boia() e tocar "boia.wav"."""
        # Se o jogador estiver mergulhando, passa por baixo da boia sem bater
        if partida.jogador.mergulhando:
            return

        # Se bateu: desativa nova colisão, marca como atingida, aproxima o tubarão e toca o som
        self.ativo = False
        self.atingida = True
        self.hora_batida = pygame.time.get_ticks() / 1000.0
        partida.bater_em_boia()
        recursos.tocar_som("boia.wav")

    def desenhar(self, tela, z):
        x, y, s = projetar(self.faixa, z)

        desloc = 0.0
        if self.atingida:
            t = pygame.time.get_ticks() / 1000.0 - self.hora_batida
            if 0 <= t < 1.2:
                forca = 1.0 - (t / 1.2)
                desloc = math.sin(t * 25) * 15 * s * forca

        larg = max(4, int(self.largura * s))
        alt = max(4, int(self.altura * s))

        if self.imagem is not None:
            recursos.desenhar_sprite(
                tela, self.imagem, int(x + desloc), int(y), larg, alt, self.cor
            )
            return

        ret = pygame.Rect(0, 0, larg, alt)
        ret.midbottom = (int(x + desloc), int(y))
        pygame.draw.rect(tela, self.cor, ret)

        faixa_alt = max(2, alt // 4)
        ret_listra = pygame.Rect(ret.left, ret.centery - faixa_alt // 2, larg, faixa_alt)
        pygame.draw.rect(tela, BRANCO, ret_listra)


class Piche(Obstaculo):
    tipo = "piche"
    cor = PRETO
    nome_imagem = "piche.png"
    largura = 95
    altura = 26

    # mergulhar não salva do piche, tem que trocar de faixa
    def ao_colidir(self, partida):
        self.ativo = False
        partida.jogador.ativar_lentidao()
        recursos.tocar_som("piche.wav")

    def desenhar(self, tela, z):
        if self.imagem is not None:
            super().desenhar(tela, z)
            return

        x, y, s = projetar(self.faixa, z)
        larg = max(6, int(self.largura * s))
        alt = max(3, int(self.altura * s))

        ret = pygame.Rect(0, 0, larg, alt)
        ret.midbottom = (int(x), int(y))
        pygame.draw.ellipse(tela, self.cor, ret)

        # Brilho que pulsa suavemente na mancha de piche
        pulso = (math.sin(pygame.time.get_ticks() / 300.0 + self.metro) + 1) / 2
        brilho_larg = max(3, int(larg * (0.28 + 0.10 * pulso)))
        brilho_alt = max(2, int(alt * 0.28))

        ret_brilho = pygame.Rect(0, 0, brilho_larg, brilho_alt)
        ret_brilho.center = (ret.left + int(larg * 0.35), ret.top + int(alt * 0.38))
        cor_brilho = (90 + int(45 * pulso), 100 + int(50 * pulso), 125 + int(55 * pulso))
        pygame.draw.ellipse(tela, cor_brilho, ret_brilho)
