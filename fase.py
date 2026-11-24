"""
fase.py — MONTA A FASE E DESENHA O MAR
========================================
Dono: Integrante 5 (Mundo: obstáculos + fase)

A classe Fase:
    1. lê as posições do arquivo fase_dados.py (feito pelo Integrante 1)
    2. cria um objeto (Lata, Boia, ...) para cada posição, guardando todos em self.objetos
    3. desenha o céu, o mar, as faixas e os objetos que estão à vista

O que JÁ FUNCIONA: criar objetos, desenhar mar/faixas/ondas, desenhar objetos
do mais longe para o mais perto, saber quando a pista acabou.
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
        self.objetos = []

        # Para cada lista do arquivo de dados, cria os objetos da classe certa
        receitas = [
            (fase_dados.LATAS, Lata),
            (fase_dados.SACOS, SacoPlastico),
            (fase_dados.GARRAFAS, GarrafaVidro),
            (fase_dados.BOIAS, Boia),
            (fase_dados.PICHES, Piche),
        ]
        for posicoes, Classe in receitas:
            for faixa, metro in posicoes:
                self.objetos.append(Classe(faixa, metro))

    # ------------------------------------------------------------------
    def total_de(self, tipo):
        """Quantos objetos de um tipo existem na fase (ex.: total_de("lata"))."""
        return sum(1 for obj in self.objetos if obj.tipo == tipo)

    def chegou_ao_fim(self, metros_jogador):
        return metros_jogador >= self.comprimento

    def objetos_a_vista(self, metros_jogador):
        """Lista de (objeto, z) visíveis, do MAIS LONGE para o MAIS PERTO.

        Desenhar nessa ordem faz o que está perto ficar "por cima" do que está longe.
        """
        lista = []
        for obj in self.objetos:
            z = obj.metro - metros_jogador
            if obj.visivel and esta_visivel(z):
                lista.append((obj, z))
        lista.sort(key=lambda par: par[1], reverse=True)
        return lista

    # ------------------------------------------------------------------
    # DESENHO
    # ------------------------------------------------------------------
    def desenhar_mar(self, tela, metros_jogador):
        # Céu e mar
        tela.fill(AZUL_CEU)
        pygame.draw.rect(tela, AZUL_MAR, (0, HORIZONTE_Y, LARGURA, ALTURA - HORIZONTE_Y))

        # "Ondas": linhas horizontais a cada 10 m, que andam junto com o jogador.
        # Isso dá a sensação de movimento!
        espaco = 10
        primeira = espaco - (metros_jogador % espaco)
        z = primeira
        while z < DISTANCIA_VISIVEL:
            _, y, s = projetar(FAIXA_MEIO, z)
            meia_largura = int(DISTANCIA_FAIXAS * 1.6 * s)
            pygame.draw.line(tela, AZUL_MAR_FUNDO, (CENTRO_X - meia_largura, int(y)),
                             (CENTRO_X + meia_largura, int(y)), 1)
            z += espaco

        # Divisórias entre as faixas (linhas que vão até o horizonte)
        for divisoria in (0.5, 1.5):
            x_perto, y_perto, _ = projetar(divisoria, -5)
            x_longe, y_longe, _ = projetar(divisoria, DISTANCIA_VISIVEL)
            pygame.draw.line(tela, BRANCO, (x_perto, y_perto), (x_longe, y_longe), 2)

        # TODO(Integrante 5 - Mundo): desenhar a orla de Boa Viagem no horizonte
        #      (prédios, areia, coqueiros) — o Integrante 1 pode fazer a imagem
        #      "horizonte.png" e você desenha ela aqui.
        # TODO(Integrante 5 - Mundo): desenhar a LINHA DE CHEGADA quando
        #      self.comprimento - metros_jogador < DISTANCIA_VISIVEL.

    def desenhar_objetos(self, tela, metros_jogador):
        for obj, z in self.objetos_a_vista(metros_jogador):
            obj.desenhar(tela, z)
