
"""
objeto_mar.py — CLASSE-MÃE DE TUDO QUE FICA PARADO NO MAR
=========================================================
Aluna: Clara Galamba
"""

from src.nucleo.config import *
from src.nucleo.perspectiva import projetar, esta_visivel
from src.nucleo import recursos


class ObjetoDoMar:
    tipo = "objeto"
    cor = BRANCO
    nome_imagem = None
    largura = 40
    altura = 40

    def __init__(self, faixa, metro):
        self.faixa = faixa
        self.metro = metro
        self.ativo = True
        self.visivel = True
        self.imagem = None

        if self.nome_imagem != None:
            self.imagem = recursos.carregar_imagem(self.nome_imagem)

    def ao_colidir(self, partida):
        pass

    def desenhar(self, tela, z):
        if not self.ativo or not self.visivel or not esta_visivel(z):
            return

        x, y, s = projetar(self.faixa, z)

        largura = int(self.largura * s)
        altura = int(self.altura * s)

        recursos.desenhar_sprite(
            tela,
            self.imagem,
            x,
            y,
            largura,
            altura,
            self.cor
        )

    def __repr__(self):
        return f"{self.__class__.__name__}(faixa={self.faixa}, metro={self.metro})"
