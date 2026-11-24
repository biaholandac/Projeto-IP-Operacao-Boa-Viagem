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
        self.nova_partida()
        # dicionário com as telas no import: nome do estado -> objeto da tela

        self.telas = { "menu": TelaMenu(self), "intro": TelaIntro(self), "jogando": TelaJogo(self), "vitoria": TelaVitoria(self), "captura": TelaCaptura(self), "derrota_tempo": TelaDerrotaTempo(self) }
        #nome da tela
        self.estado = None  
        #objeto da tela    
        self.tela_atual = None   
        self.mudar_estado("menu")

    def mudar_estado(self, nome):
        # troca a tela atual pela tela 'nome'
        self.estado = nome
        self.tela_atual = self.telas[nome]
        self.tela_atual.ao_entrar()

    def nova_partida(self):
        #sai da partida antiga e cria uma nova (para jogar de novo)
        self.partida = Partida()

    def sair(self):
        """Faz o loop principal parar (o jogo fecha)."""
        self.rodando = False

    def passo(self, dt, eventos):
        # é um quadro do jogo: eventos -> atualizar -> desenhar
        for evento in eventos:
            if evento.type == pygame.QUIT:
                self.sair()
            else:
                self.tela_atual.lidar_evento(evento)
        self.tela_atual.atualizar(dt)
        self.tela_atual.desenhar(self.tela)

    def executar(self):
        #loop principal, só termina quando self.rodando vira False
        while self.rodando:
            # tick(FPS) espera o tempo certo e diz quantos milissegundos passaram
            dt = self.relogio.tick(FPS) / 1000

            self.passo(dt, pygame.event.get())

            pygame.display.flip()   # mostra na janela o que foi desenhado
        pygame.quit()
