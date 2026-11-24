"""
coletaveis.py — OS ITENS QUE O JOGADOR COLETA
===============================================
Dono: Clara

Três tipos de coletáveis (o mínimo pedido pela disciplina é 3!):
    Lata          -> conta para a meta (6)
    SacoPlastico  -> conta para a meta (6)
    GarrafaVidro  -> NÃO conta para a meta, mas dá TURBO de velocidade

Todos herdam de Coletavel, que herda de ObjetoDoMar (ver objeto_mar.py).

Quando o jogador encosta, a partida chama item.ao_colidir(partida), que deve:
    1. sumir com o item (ativo = False, visivel = False)
    2. avisar a partida para contar o item e dar pontos (partida.registrar_coleta)
    3. aplicar o efeito especial do item (método efeito)
    4. tocar o som
"""

from config import *
from objeto_mar import ObjetoDoMar
import recursos


class Coletavel(ObjetoDoMar):
    pontos = 0
    nome_som = "coleta.wav"

    def ao_colidir(self, partida):
        """Os 4 passos descritos lá em cima."""
        # TODO(Clara)
        pass

    def efeito(self, partida):
        """Efeito especial do item. Por padrão: nenhum. As filhas podem reescrever."""
        pass


class Lata(Coletavel):
    tipo = "lata"
    nome_imagem = "lata.png"
    # TODO(Clara): definir cor, pontos (PONTOS_LATA), largura e altura.


class SacoPlastico(Coletavel):
    tipo = "saco"
    nome_imagem = "saco.png"
    # TODO(Clara): definir cor, pontos (PONTOS_SACO), largura e altura.


class GarrafaVidro(Coletavel):
    tipo = "garrafa"
    nome_imagem = "garrafa.png"
    nome_som = "turbo.wav"
    # TODO(Clara): definir cor, pontos (PONTOS_GARRAFA), largura e altura.

    def efeito(self, partida):
        """A garrafa liga o turbo do jogador (partida.jogador.ativar_turbo())."""
        # TODO(Clara)
        pass
