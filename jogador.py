"""
jogador.py — A PERSONAGEM QUE O USUÁRIO CONTROLA
==================================================
Dono: Bia N

O jogador anda sempre para frente (sozinho) e o usuário só escolhe:
    - trocar de faixa:  setas ESQUERDA / DIREITA (ou A / D)
    - mergulhar:        seta PARA BAIXO ou ESPAÇO (ou S) -> passa por baixo da boia

Atributos e métodos que OUTRAS partes do jogo vão usar (não mude os nomes
sem avisar o grupo!):
    self.faixa         -> 0, 1 ou 2 (usado nas colisões)
    self.metros        -> quantos metros já andou desde o começo da fase
    self.mergulhando   -> True enquanto está debaixo d'água (a boia confere isso)
    velocidade()       -> metros por segundo agora (o tubarão usa isso)
    ativar_turbo()     -> chamado pela Garrafa de vidro
    ativar_lentidao()  -> chamado pelo Piche
"""

import pygame

from config import *
from perspectiva import projetar
import recursos


class Jogador:
    def __init__(self):
        # TODO(Bia N): dar os valores iniciais certos (veja config.py).
        self.faixa = 0                # faixa "de verdade" (deve começar no meio)
        self.posicao_visual = 0.0     # faixa usada só para DESENHAR (pode ser 1.4, 1.7...)
        self.metros = 0.0             # distância percorrida na fase

        # Mergulho
        self.mergulhando = False
        self.tempo_mergulho = 0.0     # quanto tempo de mergulho ainda falta
        self.espera_mergulho = 0.0    # quanto tempo até poder mergulhar de novo

        # Efeitos (contagem regressiva em segundos; 0 = desligado)
        self.tempo_turbo = 0.0
        self.tempo_lentidao = 0.0

        # Imagens: carregar "jogador.png" e "jogador_mergulho.png" com recursos.py
        self.imagem = None
        self.imagem_mergulho = None
        # TODO(Bia N): carregar as imagens com recursos.carregar_imagem(...)

    # ------------------------------------------------------------------
    # CONTROLES
    # ------------------------------------------------------------------
    def lidar_evento(self, evento):
        """Recebe um evento do pygame e reage às teclas.

        Só interessa evento.type == pygame.KEYDOWN (tecla apertada).
        Esquerda/A -> mover_esquerda(); Direita/D -> mover_direita();
        Baixo/S/Espaço -> mergulhar().
        """
        # TODO(Bia N)
        pass

    def mover_esquerda(self):
        """Vai uma faixa para a esquerda, sem sair da pista (mínimo: FAIXA_ESQUERDA)."""
        # TODO(Bia N)
        pass

    def mover_direita(self):
        """Vai uma faixa para a direita, sem sair da pista (máximo: FAIXA_DIREITA)."""
        # TODO(Bia N)
        pass

    def mergulhar(self):
        """Começa um mergulho de DURACAO_MERGULHO segundos.

        Não deixa mergulhar se já estiver mergulhando ou se ainda estiver na
        espera (ESPERA_MERGULHO). Pode tocar o som "mergulho.wav".
        """
        # TODO(Bia N)
        pass

    # ------------------------------------------------------------------
    # EFEITOS (chamados pelos itens)
    # ------------------------------------------------------------------
    def ativar_turbo(self):
        """Liga o turbo por DURACAO_TURBO segundos (garrafa de vidro)."""
        # TODO(Bia N)
        # Decidir com o grupo: o turbo cancela a lentidão do piche?
        pass

    def ativar_lentidao(self):
        """Liga a lentidão por DURACAO_LENTIDAO segundos (piche)."""
        # TODO(Bia N)
        pass

    def tem_turbo(self):
        """True se o turbo ainda está ligado."""
        # TODO(Bia N)
        return False

    def tem_lentidao(self):
        """True se a lentidão ainda está ligada."""
        # TODO(Bia N)
        return False

    def velocidade(self):
        """Velocidade atual em metros por segundo.

        Parte de VELOCIDADE_NORMAL e multiplica por MULTIPLICADOR_TURBO e/ou
        MULTIPLICADOR_LENTIDAO, se esses efeitos estiverem ligados.
        """
        # TODO(Bia N)
        return 0.0

    # ------------------------------------------------------------------
    # ATUALIZAR (chamado 60x por segundo; dt = segundos desde o último quadro)
    # ------------------------------------------------------------------
    def atualizar(self, dt):
        """Um quadro do jogador. Deve:
            1. andar para frente (metros += velocidade * dt)
            2. diminuir os tempos de turbo e lentidão (sem ficar negativo)
            3. contar o tempo do mergulho e terminar o mergulho quando acabar
            4. atualizar a posicao_visual (extra: troca de faixa suave)
        """
        # TODO(Bia N)
        pass

    # ------------------------------------------------------------------
    # DESENHAR
    # ------------------------------------------------------------------
    def desenhar(self, tela):
        """Desenha o jogador perto da câmera (z = 0) na faixa posicao_visual.

        Dica: x, y, s = projetar(self.posicao_visual, 0) dá a posição na tela.
        Enquanto não tiver imagem, um retângulo serve. Mergulhando, desenhe
        algo diferente (sombra, bolhas...).
        """
        # TODO(Bia N)
        pass
