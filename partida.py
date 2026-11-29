"""
partida.py — UMA PARTIDA (do começo da fase até vencer ou perder)
===================================================================
Dona: Bia H

A Partida é a "cola" que junta tudo durante o jogo:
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

        self.verificar_colisoes()
        self.verificar_fim()

    # ------------------------------------------------------------------
    # COLISÕES
    # ------------------------------------------------------------------
    def verificar_colisoes(self):
        """Confere se o jogador encostou em algum objeto do mar.

        Encostar = mesma faixa E distância bem pequena (ALCANCE_COLISAO).
        A distância de um objeto até o jogador é obj.metro - jogador.metros.
        Ignore objetos com obj.ativo == False.

        Não importa se é lata, boia ou piche: chame obj.ao_colidir(self) e o
        PRÓPRIO objeto decide o que fazer. Isso é POLIMORFISMO.
        """
        # TODO(Bia H)
        pass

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
        # TODO(Bia H, extra): tremer a tela por um instante quando bater.

    # ------------------------------------------------------------------
    # FIM DE JOGO
    # ------------------------------------------------------------------
    def meta_cumprida(self):
        """True se já coletou META_LATAS latas e META_SACOS sacos."""
        # TODO(Bia H)
        return False

    def verificar_fim(self):
        """Decide se a partida acabou e preenche self.resultado.

        A ordem importa:
            1. o tubarão pegou?            -> "captura"
            2. a meta foi cumprida?        -> "vitoria" (+ bônus pelo tempo que sobrou)
            3. o tempo ou a pista acabou?  -> "derrota_tempo"
        """
        # TODO(Bia H)
        pass

    # ------------------------------------------------------------------
    def desenhar(self, tela):
        """Desenha tudo, nesta ordem (o que vem depois fica por cima):
        mar -> objetos (do mais longe para o mais perto) -> tubarão -> jogador -> HUD
        """
        # TODO(Bia H)
        pass
