"""
cenas_tubarao.py — CENA DE CAPTURA (derrota) e CENA DE VITÓRIA
=================================================================
Dono: Luiza

As duas cenas têm o tubarão como estrela, por isso ficam com a dona do tubarão:
    TelaCaptura -> o tubarão encostou no jogador (derrota)
    TelaVitoria -> mar limpo, o tubarão vai embora comendo peixes (vitória)

São telas como as de telas.py: HERDAM de Tela e reescrevem os mesmos 4 métodos
(ao_entrar, lidar_evento, atualizar, desenhar).
"""

import math
import pygame

from config import *
from telas import Tela, texto_centralizado, apertou
import recursos


class TelaCaptura(Tela):
    """Derrota: o tubarão pegou o jogador."""

    def ao_entrar(self):
        """Roda uma vez quando a cena começa (ex.: parar a música, tocar "mordida.wav")."""
        super().ao_entrar()
        # TODO(Luiza)

    def lidar_evento(self, evento):
        """ENTER volta ao menu; R tenta de novo (vai para "intro")."""
        # TODO(Luiza)
        pass

    def desenhar(self, tela):
        """Animação da mordida + texto "O tubarão te pegou!" + pontos."""
        # TODO(Luiza)
        pass


class TelaVitoria(Tela):
    """Vitória: o mar ficou limpo e o tubarão vai comer peixes."""

    def ao_entrar(self):
        """Roda uma vez: tocar "vitoria.ogg" e criar a lista de peixes da cena."""
        super().ao_entrar()
        self.peixes = []   # cada peixe pode ser [x, y, velocidade]
        # TODO(Luiza)

    def lidar_evento(self, evento):
        """ENTER volta ao menu."""
        # TODO(Luiza)
        pass

    def atualizar(self, dt):
        """Mexe os peixes e o tubarão. Quando o tubarão encosta num peixe,
        remova o peixe da lista."""
        super().atualizar(dt)
        # TODO(Luiza)

    def desenhar(self, tela):
        """Mar limpo, peixes, tubarão e o texto de vitória com os pontos."""
        # TODO(Luiza)
        pass
