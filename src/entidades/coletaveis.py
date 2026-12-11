
"""
coletaveis.py — OS ITENS QUE O JOGADOR COLETA
===============================================
Aluna: Clara Galamba
"""

from src.nucleo.config import *
from src.entidades.objeto_mar import ObjetoDoMar
from src.nucleo import recursos


class Coletavel(ObjetoDoMar):
    pontos = 0
    nome_som = "coleta.wav"

    def ao_colidir(self, partida):
        # faz o item desaparecer
        self.ativo = False
        self.visivel = False
        # registra a coleta 
        partida.registrar_coleta(self)
        # aplica o efeito 
        self.efeito(partida)
        # toca o som do item
        recursos.tocar_som(self.nome_som)

    def efeito(self, partida):
        pass


class Lata(Coletavel):
    tipo = "lata"
    nome_imagem = "lata.png"
    cor = CINZA
    pontos = PONTOS_LATA


class SacoPlastico(Coletavel):
    tipo = "saco"
    nome_imagem = "saco.png"
    cor = VERDE
    pontos = PONTOS_SACO


class GarrafaVidro(Coletavel):
    tipo = "garrafa"
    nome_imagem = "garrafa.png"
    nome_som = "turbo.wav"
    cor = VERDE_GARRAFA
    pontos = PONTOS_GARRAFA

    def efeito(self, partida):
        partida.jogador.ativar_turbo()
