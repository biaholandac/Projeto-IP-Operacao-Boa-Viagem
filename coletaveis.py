"""
coletaveis.py — OS ITENS QUE O JOGADOR COLETA
===============================================
Dono: Integrante 4 (Coletáveis + recursos)

Três tipos de coletáveis (o mínimo pedido pela disciplina é 3!):
    Lata          -> conta para a meta (6)
    SacoPlastico  -> conta para a meta (6)
    GarrafaVidro  -> NÃO conta para a meta, mas dá TURBO de velocidade (~3 s)

Todos herdam de Coletavel, que herda de ObjetoDoMar (ver objeto_mar.py).

Quando o jogador encosta, a partida chama item.ao_colidir(partida), que:
    1. some com o item (ativo = False, visivel = False)
    2. avisa a partida para contar o item e dar pontos (partida.registrar_coleta)
    3. aplica o efeito especial do item (método efeito)
    4. toca o som

O que JÁ FUNCIONA: as 3 classes, coleta, contagem, pontos e turbo da garrafa.
"""

from config import *
from objeto_mar import ObjetoDoMar
import recursos


class Coletavel(ObjetoDoMar):
    pontos = 0
    nome_som = "coleta.wav"

    def ao_colidir(self, partida):
        self.ativo = False
        self.visivel = False
        partida.registrar_coleta(self)
        self.efeito(partida)
        recursos.tocar_som(self.nome_som)
        # TODO(Integrante 4 - Coletáveis): mostrar um "+100" subindo na tela
        #      no lugar onde o item foi pego (dica: criar uma lista de textos
        #      flutuantes na partida, cada um com x, y e tempo de vida).

    def efeito(self, partida):
        """Efeito especial do item. Por padrão: nenhum. As filhas podem reescrever."""
        pass

    # TODO(Integrante 4 - Coletáveis): fazer os itens "boiarem" (subir e descer
    #      devagar). Dica: reescreva desenhar(self, tela, z) aqui, somando
    #      math.sin(self.metro + tempo) * 3 ao y antes de desenhar.


class Lata(Coletavel):
    tipo = "lata"
    cor = VERMELHO
    nome_imagem = "lata.png"
    pontos = PONTOS_LATA
    largura = 30
    altura = 44


class SacoPlastico(Coletavel):
    tipo = "saco"
    cor = BRANCO
    nome_imagem = "saco.png"
    pontos = PONTOS_SACO
    largura = 46
    altura = 40


class GarrafaVidro(Coletavel):
    tipo = "garrafa"
    cor = VERDE_GARRAFA
    nome_imagem = "garrafa.png"
    nome_som = "turbo.wav"
    pontos = PONTOS_GARRAFA
    largura = 22
    altura = 56

    def efeito(self, partida):
        partida.jogador.ativar_turbo()
