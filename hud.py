"""
hud.py — PLACAR, CONTADORES E CRONÔMETRO
==========================================
Dono: Bia N

HUD = "heads-up display": as informações desenhadas por cima do jogo.
Deve mostrar: pontos, latas x/6, sacos x/6, garrafas, tempo restante e avisos
(turbo, lentidão, tubarão perto).

A disciplina EXIGE que a contagem de cada tipo de coletável apareça na tela!
"""

import pygame

from config import *
import recursos


class Cronometro:
    """Conta o tempo de trás para frente: 120, 119, ... 0."""

    def __init__(self, limite):
        self.limite = limite
        self.restante = 0.0
        # TODO(Bia N): o tempo restante deve começar igual ao limite.

    def atualizar(self, dt):
        """Tira dt segundos do tempo restante (sem ficar negativo)."""
        # TODO(Bia N)
        pass

    def acabou(self):
        """True quando o tempo restante chegou a zero."""
        # TODO(Bia N)
        return False

    def texto(self):
        """Devolve o tempo como texto 'minutos:segundos', ex.: '1:05'.

        Dica: use // (divisão inteira) e % (resto). '{:02d}' escreve 5 como 05.
        """
        # TODO(Bia N)
        return ""


class HUD:
    def __init__(self):
        # Fontes e ícones (use recursos.fonte(...) e recursos.carregar_imagem(...))
        self.fonte_grande = None
        self.fonte = None
        self.icone_lata = None
        self.icone_saco = None
        # TODO(Bia N): carregar as fontes e os ícones.

    def _texto(self, tela, texto, x, y, cor=BRANCO, fonte=None):
        """Escreve um texto na posição (x, y). Dica: uma 'sombra' preta
        desenhada 2 pixels ao lado ajuda a ler em cima do mar."""
        # TODO(Bia N)
        pass

    def desenhar(self, tela, partida):
        """Desenha o placar por cima do jogo.

        Os dados estão na partida: partida.contagem, partida.pontos,
        partida.cronometro, partida.jogador e partida.tubarao.
        """
        # TODO(Bia N)
        # TODO(Bia N, extra): barrinha mostrando a distância do tubarão.
        pass
