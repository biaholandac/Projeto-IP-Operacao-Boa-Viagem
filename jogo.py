"""
jogo.py — O "MOTOR": abre a janela, roda o loop e troca de tela
=================================================================
Dono: Integrante 6 (Base: loop, telas, HUD, timer)

O LOOP DO JOGO (o coração de qualquer jogo):

    enquanto o jogo estiver rodando:
        1. ver eventos (teclas, fechar janela)  -> tela_atual.lidar_evento(...)
        2. atualizar a lógica                   -> tela_atual.atualizar(dt)
        3. desenhar tudo                        -> tela_atual.desenhar(...)
        4. mostrar o desenho na janela          -> pygame.display.flip()

Isso roda 60 vezes por segundo (FPS). "dt" é quanto tempo passou desde o
quadro anterior (~0,016 s). Usamos dt para que a velocidade do jogo seja a
mesma em computadores rápidos e lentos.

ESTADOS: o jogo está sempre em UMA tela. O nome da tela atual fica em self.estado.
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
        recursos.iniciar_audio()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO)
        self.relogio = pygame.time.Clock()
        self.rodando = True
        self.partida = Partida()   # a partida atual (recriada a cada "jogar")

        # Nome do estado -> objeto da tela
        self.telas = {
            "menu": TelaMenu(self),
            "intro": TelaIntro(self),
            "jogando": TelaJogo(self),
            "vitoria": TelaVitoria(self),
            "captura": TelaCaptura(self),
            "derrota_tempo": TelaDerrotaTempo(self),
        }
        self.estado = None
        self.tela_atual = None
        self.mudar_estado("menu")

    def mudar_estado(self, nome):
        self.estado = nome
        self.tela_atual = self.telas[nome]
        self.tela_atual.ao_entrar()

    def nova_partida(self):
        self.partida = Partida()

    def sair(self):
        self.rodando = False

    def passo(self, dt, eventos):
        """UM quadro do jogo. Separado do loop para os testes poderem chamar."""
        for evento in eventos:
            if evento.type == pygame.QUIT:
                self.sair()
            else:
                self.tela_atual.lidar_evento(evento)
        self.tela_atual.atualizar(dt)
        self.tela_atual.desenhar(self.tela)

    def executar(self):
        """O loop principal. Só termina quando self.rodando vira False."""
        while self.rodando:
            # tick(FPS) espera o tempo certo e diz quantos milissegundos passaram
            dt = self.relogio.tick(FPS) / 1000
            dt = min(dt, 0.05)  # se o PC travar, não deixa o jogo "pular" demais
            self.passo(dt, pygame.event.get())
            pygame.display.flip()
        pygame.quit()
