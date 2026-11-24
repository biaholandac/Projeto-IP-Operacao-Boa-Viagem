"""
obstaculos.py — O QUE ATRAPALHA O JOGADOR
===========================================
Dono: Lucia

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


class Obstaculo(ObjetoDoMar):
    """Classe-mãe dos obstáculos (fica fácil criar outros depois)."""
    pass


class Boia(Obstaculo):
    tipo = "boia"
    nome_imagem = "boia.png"
    # TODO(Lucia): definir cor, largura e altura.

    def __init__(self, faixa, metro):
        super().__init__(faixa, metro)   # chama o __init__ da classe-mãe
        self.atingida = False            # vira True quando o jogador bate

    def ao_colidir(self, partida):
        """Se partida.jogador.mergulhando: não acontece nada (passou por baixo).
        Senão: desativar a boia (para não bater duas vezes), marcar atingida,
        chamar partida.bater_em_boia() e tocar "boia.wav"."""
        # TODO(Lucia)
        pass

    def desenhar(self, tela, z):
        """Com imagem: use o desenhar da classe-mãe (super().desenhar(tela, z)).
        Sem imagem: desenhe uma boia provisória (ex.: retângulo laranja com listra)."""
        # TODO(Lucia)
        pass


class Piche(Obstaculo):
    tipo = "piche"
    nome_imagem = "piche.png"
    # TODO(Lucia): definir cor, largura e altura (bem achatado).

    def ao_colidir(self, partida):
        """Desativar o piche, chamar partida.jogador.ativar_lentidao() e tocar "piche.wav"."""
        # TODO(Lucia)
        pass

    def desenhar(self, tela, z):
        """Com imagem: super().desenhar(tela, z). Sem imagem: uma elipse preta achatada."""
        # TODO(Lucia)
        pass
