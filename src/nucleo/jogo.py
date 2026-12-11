"""
jogo.py — O "MOTOR": abre a janela, roda o loop e troca de tela
=================================================================
Aluna: Beatriz Holanda
"""

import pygame

from src.nucleo.config import *
from src.nucleo import recursos
from src.nucleo.partida import Partida
from src.interface.telas import TelaMenu, TelaIntro, TelaJogo, TelaDerrotaTempo
from src.interface.cenas_tubarao import TelaCaptura, TelaVitoria


class Jogo:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO)
        self.relogio = pygame.time.Clock()
        self.rodando = True

        recursos.iniciar_audio()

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
