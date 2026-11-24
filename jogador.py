"""
jogador.py — A PERSONAGEM QUE O USUÁRIO CONTROLA
==================================================
Dono: Integrante 2 (Jogador)

O jogador anda sempre para frente (sozinho) e o usuário só escolhe:
    - trocar de faixa:  ← / →   (ou A / D)
    - mergulhar:        ↓ ou ESPAÇO (ou S)  -> passa por baixo da boia

Atributos importantes que OUTRAS partes do jogo leem:
    self.faixa         -> 0, 1 ou 2 (usado nas colisões)
    self.metros        -> quantos metros já andou desde o começo da fase
    self.mergulhando   -> True enquanto está debaixo d'água (a boia confere isso)
    velocidade()       -> metros por segundo agora (o tubarão usa isso)
    ativar_turbo()     -> chamado pela Garrafa de vidro
    ativar_lentidao()  -> chamado pelo Piche

O que JÁ FUNCIONA: trocar de faixa, mergulhar com tempo, turbo, lentidão, andar.
"""

import pygame

from config import *
from perspectiva import projetar
import recursos


class Jogador:
    def __init__(self):
        self.faixa = FAIXA_MEIO           # faixa "de verdade" (lógica)
        self.posicao_visual = float(self.faixa)  # faixa usada só para DESENHAR (pode ser 1.4, 1.7...)
        self.metros = 0.0                 # distância percorrida na fase

        # Mergulho
        self.mergulhando = False
        self.tempo_mergulho = 0.0         # quanto tempo de mergulho ainda falta
        self.espera_mergulho = 0.0        # quanto tempo até poder mergulhar de novo

        # Efeitos (contagem regressiva em segundos; 0 = desligado)
        self.tempo_turbo = 0.0
        self.tempo_lentidao = 0.0

        # Imagens (None se o arquivo ainda não existe -> desenha retângulo)
        self.imagem = recursos.carregar_imagem("jogador.png")
        self.imagem_mergulho = recursos.carregar_imagem("jogador_mergulho.png")

    # ------------------------------------------------------------------
    # CONTROLES
    # ------------------------------------------------------------------
    def lidar_evento(self, evento):
        """Recebe um evento do pygame (tecla apertada) e reage."""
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
        """Começa um mergulho, se não estiver mergulhando nem esperando."""
        if self.mergulhando or self.espera_mergulho > 0:
            return
        self.mergulhando = True
        self.tempo_mergulho = DURACAO_MERGULHO
        recursos.tocar_som("mergulho.wav")

    # ------------------------------------------------------------------
    # EFEITOS (chamados pelos itens)
    # ------------------------------------------------------------------
    def ativar_turbo(self):
        self.tempo_turbo = DURACAO_TURBO
        # TODO(Integrante 2 - Jogador): decidir com o grupo: o turbo deve cancelar
        #      a lentidão do piche? Se sim, coloque: self.tempo_lentidao = 0

    def ativar_lentidao(self):
        self.tempo_lentidao = DURACAO_LENTIDAO

    def tem_turbo(self):
        return self.tempo_turbo > 0

    def tem_lentidao(self):
        return self.tempo_lentidao > 0

    def velocidade(self):
        """Velocidade atual em metros por segundo (já com turbo/lentidão)."""
        v = VELOCIDADE_NORMAL
        if self.tem_turbo():
            v *= MULTIPLICADOR_TURBO
        if self.tem_lentidao():
            v *= MULTIPLICADOR_LENTIDAO
        return v

    # ------------------------------------------------------------------
    # ATUALIZAR (chamado 60x por segundo; dt = segundos desde o último quadro)
    # ------------------------------------------------------------------
    def atualizar(self, dt):
        # 1) Andar para frente
        self.metros += self.velocidade() * dt

        # 2) Contar o tempo dos efeitos (nunca deixa ficar negativo)
        self.tempo_turbo = max(0.0, self.tempo_turbo - dt)
        self.tempo_lentidao = max(0.0, self.tempo_lentidao - dt)

        # 3) Mergulho
        if self.mergulhando:
            self.tempo_mergulho -= dt
            if self.tempo_mergulho <= 0:
                self.mergulhando = False
                self.espera_mergulho = ESPERA_MERGULHO
        else:
            self.espera_mergulho = max(0.0, self.espera_mergulho - dt)

        # 4) Posição visual (para o desenho)
        # TODO(Integrante 2 - Jogador): fazer a troca de faixa ser SUAVE.
        #      Hoje o desenho "teleporta". Ideia: a cada quadro, aproxime
        #      self.posicao_visual de self.faixa um pouquinho:
        #          passo = VELOCIDADE_TROCA_FAIXA * dt
        #          if self.posicao_visual < self.faixa:
        #              self.posicao_visual = min(self.faixa, self.posicao_visual + passo)
        #          elif ... (o mesmo para o outro lado)
        self.posicao_visual = float(self.faixa)

    # ------------------------------------------------------------------
    # DESENHAR
    # ------------------------------------------------------------------
    def desenhar(self, tela):
        x, y, s = projetar(self.posicao_visual, 0)

        if self.mergulhando:
            # Placeholder do mergulho: uma "sombra" escura debaixo d'água + bolhas
            sombra = pygame.Rect(0, 0, int(70 * s), int(24 * s))
            sombra.center = (int(x), int(y - 8))
            pygame.draw.ellipse(tela, AZUL_MAR_FUNDO, sombra)
            for i in range(3):
                pygame.draw.circle(tela, BRANCO, (int(x - 15 + i * 15), int(y - 30 - i * 8)), 4, 1)
            # TODO(Integrante 2 - Jogador): usar self.imagem_mergulho quando existir
            return

        # Placeholder: prancha laranja + "corpo" amarelo
        recursos.desenhar_sprite(tela, None, x, y, 90 * s, 18 * s, LARANJA)
        recursos.desenhar_sprite(tela, self.imagem, x, y - 10 * s, 44 * s, 70 * s, AMARELO)

        # TODO(Integrante 2 - Jogador): efeito visual do TURBO (ex.: rastro de espuma
        #      atrás) e da LENTIDÃO (ex.: jogador manchado de preto). Use
        #      self.tem_turbo() e self.tem_lentidao().
        # TODO(Integrante 2 - Jogador): animação de "balançar" na água
        #      (dica: somar math.sin(self.metros) * 3 ao y).
