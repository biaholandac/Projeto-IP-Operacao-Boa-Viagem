"""
partida.py — UMA PARTIDA (do começo da fase até vencer ou perder)
===================================================================
Dona: Bia H

A Partida é o que junta tudo durante o jogo:
    jogador + tubarão + fase (itens e obstáculos) + cronômetro + HUD

A cada quadro, a tela de jogo (telas.py) chama:
    partida.lidar_evento(evento) -> repassa as teclas para o jogador
    partida.atualizar(dt)        -> mexe tudo e confere colisões e fim de jogo
    partida.desenhar(tela)       -> desenha tudo na ordem certa

Quando a partida acaba, self.resultado vira uma destas palavras
(que também são nomes de telas em jogo.py):
    "vitoria"        -> coletou 6 latas e 6 sacos
    "captura"        -> o tubarão pegou
    "derrota_tempo"  -> o tempo acabou (ou a pista acabou) sem cumprir a meta
"""
import pygame
import random

from config import *
from jogador import Jogador
from tubarao import Tubarao
from fase import Fase
from hud import HUD, Cronometro


class Partida:
    def __init__(self):
        self.jogador = Jogador()
        self.tubarao = Tubarao()
        self.fase = Fase()
        self.cronometro = Cronometro(TEMPO_LIMITE)
        self.hud = HUD()

        # Quantos itens de cada tipo foram coletados
        self.contagem = {"lata": 0, "saco": 0, "garrafa": 0}
        self.pontos = 0
        self.batidas_em_boia = 0
        # None enquanto a partida está rolando
        self.resultado = None
        self.pausado = False 
        self.tremor = 0  

    # ------------------------------------------------------------------
   
    def lidar_evento(self, evento):
        # Recebe uma tecla e repassa para o jogador (tecla P liga/desliga a pausa)
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_p:
            self.pausado = not self.pausado
            return
        if self.pausado:
            return
        
        self.jogador.lidar_evento(evento)

    def atualizar(self, dt):
        #Um quadro da partida
        if self.resultado is not None or self.pausado:
            return

        self.cronometro.atualizar(dt)
        self.jogador.atualizar(dt)
        self.tubarao.atualizar(dt, self.jogador)

        if self.tremor > 0:
            self.tremor = max(0, self.tremor - dt)

        self.verificar_colisoes()
        self.verificar_fim()

    # ------------------------------------------------------------------
    # COLISÕES
    # ------------------------------------------------------------------
    
    def verificar_colisoes(self):
        #vê se o jogador encostou em alguma coisa no mar
      
        # o obj é que "decide" oq acontece qnd colide
        for obj in self.fase.objetos:
            if not obj.ativo:
                continue
            distancia = obj.metro - self.jogador.metros
            if obj.faixa == self.jogador.faixa and abs(distancia) <= ALCANCE_COLISAO:
                obj.ao_colidir(self)

    # Métodos chamados PELOS OBJETOS quando colidem -------------------
    def registrar_coleta(self, item):
        #Esse método é chamado por um coletavel, ele deve somar 1 a contagem, somar os pontos do item e afastar o tubarão
            
        self.contagem[item.tipo] += 1
        self.pontos += item.pontos
        self.tubarao.afastar(TUBARAO_AFASTA_COLETA)

    def bater_em_boia(self):
        #Chamado pela Boia. Deve contar a batida e aproximar o tubarão 

        self.batidas_em_boia += 1
        self.tubarao.aproximar(TUBARAO_APROXIMA_BOIA)
        self.tremor = 0.3
    # ------------------------------------------------------------------
    # FIM DE JOGO
    # ------------------------------------------------------------------
    
    def meta_cumprida(self):
        #cumprida se já coletou as latas e sacos
        return self.contagem['lata'] >= META_LATAS and self.contagem['saco'] >= META_SACOS

    def verificar_fim(self):
        #vê se a partida acabou e preenche self.resultado

        #tubarão pegou -> foi captura
        if self.tubarao.pegou_jogador():
            self.resultado = 'captura'
        #cumpriu a meta de pontos -> vitória
        elif self.meta_cumprida():
            self.pontos += int(self.cronometro.restante) * PONTOS_BONUS_POR_SEGUNDO
            self.resultado = 'vitoria'
        #acabou o tempo -> derrota por tempo
        elif self.cronometro.acabou() or self.fase.chegou_ao_fim(self.jogador.metros):
            self.resultado = 'derrota_tempo'

    # ------------------------------------------------------------------
    def desenhar(self, tela):
        #desenha as coisas nessa ordem mar -> obj(mais longe p mais perto) -> tubarao -> jogador -> HUD
        
        metros = self.jogador.metros
        self.fase.desenhar_mar(tela, metros)
        self.fase.desenhar_objetos(tela, metros)
        self.tubarao.desenhar(tela)
        self.jogador.desenhar(tela)
        self.hud.desenhar(tela, self)

        if self.tremor > 0:
            dx = random.randint(-6, 6)
            dy = random.randint(-4, 4)
            tela.scroll(dx, dy)