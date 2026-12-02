"""
fase.py — MONTA A FASE E DESENHA O MAR
Aluna: Beatriz Novo
"""

import pygame

from config import *
from perspectiva import projetar
import recursos


class Jogador:
    def __init__(self):
        self.faixa = FAIXA_MEIO
        self.posicao_visual = float(self.faixa)
        self.metros = 0.0

        #mergulho
        self.mergulhando = False
        self.tempo_mergulho = 0.0
        self.espera_mergulho = 0.0

        #efeitos
        self.tempo_turbo = 0.0
        self.tempo_lentidao = 0.0

        #imgs
        self.imagem = recursos.carregar_imagem("jogador.png")
        self.imagem_mergulho = recursos.carregar_imagem("jogador_mergulho.png")

    # CONTROLES

    def lidar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return
        if evento.key in (pygame.K_LEFT, pygame.K_a):
            self.mover_direita()
        elif evento.key in (pygame.K_down, pygame.K_s, pygame.K_SPACE):
            self.mergulhar()

    def mover_esquerda(self):
        if self.faixa > FAIXA_ESQUERDA:
            self.faixa -= 1

    def mover_direita(self):
        if self.faixa < FAIXA_DIREITA:
            self.faixa += 1

    def mergulhar(self):
        if self.mergulhando or self.espera_mergulho > 0:
            return
        self.mergulhando = True
        self.tempo_mergulho = DURACAO_MERGULHO
        recursos.tocar_som("mergulho.wav")

    # EFEITOS (chamados pelos itens)
   
    def ativar_turbo(self):
        self.tempo_turbo = DURACAO_TURBO
        self.tempo_lentidao = 0.0

    def ativar_lentidao(self):
        self.tempo_lentidao = DURACAO_LENTIDAO

    def tem_turbo(self):
        return self.tempo_turbo > 0

    def tem_lentidao(self):
        return self.tempo_lentidao > 0

    def velocidade(self):
        v = VELOCIDADE_NORMAL
        if self.tem_turbo():
            v *= MULTIPLICADOR_TURBO
        if self.tem_lentidao():
            v *= MULTIPLICADOR_LENTIDAO
        return v

    # ATUALIZAR (chamado 60x por segundo) (dt = segundos desde o último quadro)
    
    def atualizar(self, dt):
        #1- andar p frente
        self.metros += self.velociade() * dt

        #2- tempo efeitos
        self.tempo_turbo = max(0.0, self.tempo_turbo - dt)
        self.tempo_lentidao = max(0.0, self.tempo_lentidao - dt)

        #3- mergulho
        if self.mergulhando:
            self.tempo_mergulho -= dt
            if self.tempo_mergulho <= 0:
                self,self.mergulhando = False
                self.espera_mergulho = ESPERA_MERGULHO
        
        else:
            self.espera_mergulho = max(0.0, self.espera_mergulho - dt)

        #4- posicao visual (anda um pco por frame ate alcancar a faixa)
        passo = VELOCIDADE_TROCA_FAIXA * dt
        if self.posicao_visual < self.faixa:
            self.posicao_visual = min(self.faixa, self.posicao_visual + passo)
        elif self.posicao_visual > self.faixa:
            self.posicao_visual = max(self.faixa, self.posicao_visual - passo)

    # DESENHAR
   
    def desenhar(self, tela):
        """Desenha o jogador perto da câmera (z = 0) na faixa posicao_visual.

        Dica: x, y, s = projetar(self.posicao_visual, 0) dá a posição na tela.
        Enquanto não tiver imagem, um retângulo serve. Mergulhando, desenhe
        algo diferente (sombra, bolhas...).
        """
        # TODO(Bia N)
        pass
