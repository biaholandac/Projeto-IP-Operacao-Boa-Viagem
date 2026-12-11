"""
fase.py — MONTA A FASE E DESENHA O MAR
Aluna: Beatriz Novo
"""

import pygame

from src.nucleo.config import *
from src.nucleo import recursos
from src.nucleo.perspectiva import projetar, esta_visivel
from src.entidades.coletaveis import Lata, SacoPlastico, GarrafaVidro
from src.entidades.obstaculos import Boia, Piche
from src.fase import fase_dados


class Fase:

    #lista de obj

    def __init__(self):
        self.comprimento = fase_dados.COMPRIMENTO
        self.objetos = []   # todos os objetos do mar (latas, boias, piches...)

        receitas = [
            (fase_dados.LATAS, Lata),
            (fase_dados.SACOS, SacoPlastico),
            (fase_dados.GARRAFAS, GarrafaVidro),
            (fase_dados.BOIAS, Boia),
            (fase_dados.PICHES, Piche)
        ]

        for posicoes, Classe in receitas:
            for faixa, metro in posicoes:
                self.objetos.append(Classe(faixa, metro))
        
    #contador obj

    def total_de(self, tipo):
        soma = 0
        for obj in self.objetos:
            if obj.tipo == tipo:
                soma +=1
                
        return soma

    #fim da "pista"

    def chegou_ao_fim(self, metros_jogador):
        if metros_jogador >= self.comprimento:
            return True
        return False

    #obj visiveis

    # 1° pegar dist 
    def pegar_z(self, par):
        return par[1]

    #2° filtrar por dist
    def objetos_a_vista(self, metros_jogador):
        lista_vista = []

        for obj in self.objetos:
           
           #qnts metros a frente
           z = obj.metro -metros_jogador

           #n coletados a vista
           if obj.visivel and esta_visivel(z):
               lista_vista.append((obj, z))

        # mais longe -> mais perto
        lista_vista.sort(key= self.pegar_z, reverse = True)
        return lista_vista

    # DESENHO
  
    def desenhar_mar(self, tela, metros_jogador):
        #céu e mar
        ceu = recursos.carregar_imagem("horizonte.png")
        mar = recursos.carregar_imagem("mar.png")
        if ceu is not None and mar is not None:
            tela.blit(ceu, (0, 0))
            tela.blit(mar, (0, HORIZONTE_Y))
        else:
            tela.fill(AZUL_CEU)
            pygame.draw.rect(tela, AZUL_MAR, (0, HORIZONTE_Y, LARGURA, ALTURA - HORIZONTE_Y))

        #ondas
        espaco = 10
        z = espaco - (metros_jogador %espaco)

        while z<DISTANCIA_VISIVEL:
            _, y, s =projetar(FAIXA_MEIO, z)
            meia_largura = int(DISTANCIA_FAIXAS * 1.6 *s)

            pygame.draw.line(tela, AZUL_MAR_FUNDO, (CENTRO_X - meia_largura, int(y)),
                             (CENTRO_X + meia_largura, int(y)), 1)
            z+=espaco

        #divisoria faixas
        for divisoria in (0.5, 1.5):
            x_perto, y_perto, _ = projetar(divisoria, -5)
            x_longe, y_longe, _ = projetar(divisoria, DISTANCIA_VISIVEL)

            pygame.draw.line(tela, BRANCO, (x_perto, y_perto), (x_longe, y_longe), 2)

        #chegada
        z_chegada = self.comprimento - metros_jogador
        if -2.0 <z_chegada <DISTANCIA_VISIVEL:
            self.desenhar_linha_chegada(tela, z_chegada)

    def desenhar_linha_chegada(self, tela, z):
        # cantos da pista na parte de perto da linha
        x_esq, y_perto, _ = projetar(-0.5, z)
        x_dir, _, _ = projetar(2.5, z)
        # parte de longe da linha (a linha tem uma "profundidade")
        _, y_longe, _ = projetar(FAIXA_MEIO, z + LARGURA_LINHA_CHEGADA)

        largura_quadrado = (x_dir - x_esq) / COLUNAS_LINHA_CHEGADA
        altura = y_perto - y_longe
        
        for i in range(COLUNAS_LINHA_CHEGADA):
            if i % 2 == 0:
                cor = BRANCO
            else:
                cor = PRETO
            x = x_esq + i * largura_quadrado
            pygame.draw.rect(tela, cor, (int(x), int(y_longe), int(largura_quadrado) + 1, int(altura) + 1))

    #desenhar obj

    def desenhar_objetos(self, tela, metros_jogador):
        for obj, z in self.objetos_a_vista(metros_jogador):
            obj.desenhar(tela, z)
