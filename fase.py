"""
fase.py — MONTA A FASE E DESENHA O MAR
========================================
Dono: Bia N

A classe Fase deve:
    1. ler as posições do arquivo fase_dados.py (feito pelo João)
    2. criar um objeto (Lata, Boia, ...) para cada posição e guardar todos
       na lista self.objetos
    3. desenhar o céu, o mar, as faixas e os objetos que estão à vista
"""

import pygame

from config import *
from perspectiva import projetar, esta_visivel
from coletaveis import Lata, SacoPlastico, GarrafaVidro
from obstaculos import Boia, Piche
import fase_dados


class Fase:
    def __init__(self):
        self.comprimento = fase_dados.COMPRIMENTO
        self.objetos = []   # todos os objetos do mar (latas, boias, piches...)
        # TODO(Bia N): para cada (faixa, metro) de fase_dados.LATAS, criar
        #      Lata(faixa, metro) e colocar em self.objetos. Fazer o mesmo com
        #      SACOS (SacoPlastico), GARRAFAS (GarrafaVidro), BOIAS (Boia)
        #      e PICHES (Piche).

    # ------------------------------------------------------------------
    def total_de(self, tipo):
        """Quantos objetos de um tipo existem na fase (ex.: total_de("lata"))."""
        # TODO(Bia N)
        return 0

    def chegou_ao_fim(self, metros_jogador):
        """True se o jogador já passou do comprimento da pista."""
        # TODO(Bia N)
        return False

    def objetos_a_vista(self, metros_jogador):
        """Lista de (objeto, z) que devem aparecer, do MAIS LONGE para o MAIS PERTO.

        z = obj.metro - metros_jogador (quantos metros à frente o objeto está).
        Só entram objetos com obj.visivel e esta_visivel(z).
        Desenhar nessa ordem faz o que está perto ficar "por cima" do que está longe.
        """
        # TODO(Bia N)
        return []

    # ------------------------------------------------------------------
    # DESENHO
    # ------------------------------------------------------------------
    def desenhar_mar(self, tela, metros_jogador):
        """Desenha o fundo: céu, mar e as divisórias entre as 3 faixas.

        Dica: o horizonte fica em HORIZONTE_Y. Use projetar() para achar onde
        as linhas das faixas ficam perto e longe. Linhas de "onda" que andam
        junto com metros_jogador dão a sensação de movimento.
        """
        # TODO(Bia N)
        # TODO(Bia N, extra): orla de Boa Viagem no horizonte e linha de chegada.
        pass

    def desenhar_objetos(self, tela, metros_jogador):
        """Chama obj.desenhar(tela, z) para cada objeto à vista."""
        # TODO(Bia N)
        pass
