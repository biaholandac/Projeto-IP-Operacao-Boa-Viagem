"""
jogo.py — O "MOTOR": abre a janela, roda o loop e troca de tela
=================================================================
Dono: Bia H

O LOOP DO JOGO (o coração de qualquer jogo):

    enquanto o jogo estiver rodando:
        1. ver eventos (teclas, fechar janela)  -> tela_atual.lidar_evento(...)
        2. atualizar a lógica                   -> tela_atual.atualizar(dt)
        3. desenhar tudo                        -> tela_atual.desenhar(...)
        4. mostrar o desenho na janela          -> pygame.display.flip()

Isso roda 60 vezes por segundo (FPS). "dt" é quanto tempo passou desde o
quadro anterior (~0,016 s). Usando dt, a velocidade do jogo fica a mesma em
computadores rápidos e lentos.

ESTADOS: o jogo está sempre em UMA tela (menu, intro, jogando, vitoria,
captura, derrota_tempo). O nome da tela atual fica em self.estado.

O QUE JÁ EXISTE: só o loop mínimo, que abre uma janela azul vazia e fecha
quando você clica no X. Serve para testar se o pygame funciona.
O resto é com o grupo (procure os TODO).
"""

import pygame

from config import *
import recursos
from partida import Partida
from telas import TelaMenu, TelaIntro, TelaJogo, TelaDerrotaTempo
from cenas_tubarao import TelaCaptura, TelaVitoria


class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO)
        self.relogio = pygame.time.Clock()
        self.rodando = True

        # TODO(Bia H): ligar o som com recursos.iniciar_audio() (função da Clara).

        # A partida atual (deve ser recriada a cada "jogar de novo")
        self.partida = None
        # TODO(Bia H): criar a partida com Partida()

        # Dicionário: nome do estado -> objeto da tela
        # Ex.: {"menu": TelaMenu(self), "intro": TelaIntro(self), ...}
        self.telas = {}
        # TODO(Bia H): preencher self.telas com as 6 telas importadas lá em cima.

        self.estado = None       # nome da tela atual (ex.: "menu")
        self.tela_atual = None   # objeto da tela atual
        # TODO(Bia H): começar no menu (chamar self.mudar_estado("menu")).

    def mudar_estado(self, nome):
        """Troca a tela atual pela tela chamada 'nome'.

        Deve: guardar o nome em self.estado, pegar a tela certa no dicionário
        self.telas e chamar ao_entrar() dessa tela.
        """
        # TODO(Bia H)
        pass

    def nova_partida(self):
        """Joga fora a partida antiga e cria uma nova (para jogar de novo)."""
        # TODO(Bia H)
        pass

    def sair(self):
        """Faz o loop principal parar (o jogo fecha)."""
        self.rodando = False

    def passo(self, dt, eventos):
        """UM quadro do jogo: eventos -> atualizar -> desenhar.

        Fica separado do loop para os testes poderem chamar quadro a quadro.
        Deve: para cada evento, se for pygame.QUIT chamar self.sair(); senão,
        passar o evento para self.tela_atual.lidar_evento(evento). Depois chamar
        self.tela_atual.atualizar(dt) e self.tela_atual.desenhar(self.tela).
        """
        # TODO(Bia H)
        pass

    def executar(self):
        """O loop principal. Só termina quando self.rodando vira False."""
        while self.rodando:
            # tick(FPS) espera o tempo certo e diz quantos milissegundos passaram
            dt = self.relogio.tick(FPS) / 1000

            # Loop MÍNIMO provisório: só deixa fechar a janela e pinta de azul.
            # TODO(Bia H): trocar as 4 linhas abaixo por self.passo(dt, pygame.event.get())
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.sair()
            self.tela.fill(AZUL_MAR)

            pygame.display.flip()   # mostra na janela o que foi desenhado
        pygame.quit()
