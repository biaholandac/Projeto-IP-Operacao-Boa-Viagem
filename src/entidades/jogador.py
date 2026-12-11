"""
jogador.py — A PERSONAGEM QUE O USUÁRIO CONTROLA
Aluna: Beatriz Novo
"""

import pygame

from src.nucleo.config import *
from src.nucleo.perspectiva import projetar
from src.nucleo import recursos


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
        self.imagem_prancha = recursos.carregar_imagem("prancha.png")

    def _balanco(self):
        ciclo = (self.metros * BALANCO_VELOCIDADE) % 2   # repete: 0 ... 2, 0 ... 2
        return abs(ciclo - 1) * 2 - 1                    # vira: 1 ... -1 ... 1

    # CONTROLES

    def lidar_evento(self, evento):
        if evento.type != pygame.KEYDOWN:
            return
        if evento.key in (pygame.K_LEFT, pygame.K_a):
            self.mover_esquerda()
        elif evento.key in (pygame.K_RIGHT, pygame.K_d):
            self.mover_direita()
        elif evento.key in (pygame.K_DOWN, pygame.K_s, pygame.K_SPACE):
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
        self.metros += self.velocidade() * dt

        #2- tempo efeitos
        self.tempo_turbo = max(0.0, self.tempo_turbo - dt)
        self.tempo_lentidao = max(0.0, self.tempo_lentidao - dt)

        #3- mergulho
        if self.mergulhando:
            self.tempo_mergulho -= dt
            if self.tempo_mergulho <= 0:
                self.mergulhando = False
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
        x, y, s = projetar(self.posicao_visual, 0)
        x, y, s = projetar(self.posicao_visual, 0)
        y += self._balanco() * BALANCO_AMPLITUDE * s

        if self.mergulhando:
            self._desenhar_mergulho(tela, x, y, s)
            return

        if self.tem_turbo():
            self._desenhar_espuma(tela, x, y, s)

        recursos.desenhar_sprite(tela, self.imagem_prancha, x, y, 90 * s, 18 * s, LARANJA)
        recursos.desenhar_sprite(tela, self.imagem, x, y - 10 * s, 44 * s, 70 * s, AMARELO)

        if self.tem_lentidao():
            self._desenhar_mancha(tela, x, y, s)

    def _desenhar_mergulho(self, tela, x, y, s):
        if self.imagem_mergulho is not None:
            recursos.desenhar_sprite(tela, self.imagem_mergulho, x, y - 8 * s,
                                     70 * s, 40 * s, AZUL_MAR_FUNDO)
            return
        
        sombra = pygame.Rect(0, 0, int(70 * s), int(24 * s))
        sombra.center = (int(x), int(y - 8 * s))
        pygame.draw.ellipse(tela, AZUL_MAR_FUNDO, sombra)

        for i in range(3):
            pygame.draw.circle(tela, BRANCO, (int(x - 15 + i * 15), int(y - 30 - i * 8)), 4, 1)

    def _desenhar_espuma(self, tela, x, y, s):
        for i in range(4):
            raio = max(2, int((9 - i * 2) * s))
            y_espuma = int(y + (6 + i * 9) * s)
            for lado in (-1, 1):
                pygame.draw.circle(tela, BRANCO, (int(x + lado * 30 * s), y_espuma), raio)

    def _desenhar_mancha(self, tela, x, y, s):
        mancha = pygame.Rect(0, 0, int(60 * s), int(22 * s))
        mancha.center = (int(x), int(y - 30 * s))
        pygame.draw.ellipse(tela, PRETO, mancha)
