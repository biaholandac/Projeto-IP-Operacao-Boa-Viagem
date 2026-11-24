"""
partida.py — UMA PARTIDA (do começo da fase até vencer ou perder)
===================================================================
Dono: Integrante 6 (Base: loop, telas, HUD, timer)

A Partida é a "cola" que junta tudo durante o jogo:
    jogador + tubarão + fase (itens e obstáculos) + cronômetro + HUD

A cada quadro, a tela de jogo chama:
    partida.atualizar(dt)   -> mexe tudo e confere colisões e fim de jogo
    partida.desenhar(tela)  -> desenha tudo na ordem certa

Quando a partida acaba, self.resultado vira uma destas palavras:
    "vitoria"        -> coletou 6 latas e 6 sacos
    "captura"        -> o tubarão pegou
    "derrota_tempo"  -> o tempo acabou (ou a pista acabou) sem cumprir a meta
"""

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

        # Contagem de cada tipo de coletável (exigência da disciplina!)
        self.contagem = {"lata": 0, "saco": 0, "garrafa": 0}
        self.pontos = 0
        self.batidas_em_boia = 0
        self.resultado = None   # None enquanto a partida está rolando

    # ------------------------------------------------------------------
    def lidar_evento(self, evento):
        self.jogador.lidar_evento(evento)
        # TODO(Integrante 6 - Base): tecla P para PAUSAR (crie self.pausado e,
        #      em atualizar(), não mexa em nada enquanto estiver pausado).

    def atualizar(self, dt):
        if self.resultado is not None:
            return  # partida já acabou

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

        Encostar = mesma faixa E distância (z) bem pequena.
        Não importa se é lata, boia ou piche: chamamos ao_colidir() e o
        PRÓPRIO objeto decide o que fazer (polimorfismo).
        """
        for obj in self.fase.objetos:
            if not obj.ativo:
                continue
            if obj.faixa != self.jogador.faixa:
                continue
            z = obj.metro - self.jogador.metros
            if abs(z) < ALCANCE_COLISAO:
                obj.ao_colidir(self)

    # Métodos chamados PELOS OBJETOS quando colidem -------------------
    def registrar_coleta(self, item):
        self.contagem[item.tipo] += 1
        self.pontos += item.pontos
        self.tubarao.afastar(TUBARAO_AFASTA_COLETA)

    def bater_em_boia(self):
        self.batidas_em_boia += 1
        self.tubarao.aproximar(TUBARAO_APROXIMA_BOIA)
        # TODO(Integrante 6 - Base): tremer a tela por um instante quando bater
        #      (dica: guardar um "tempo_tremor" e desenhar tudo deslocado alguns pixels).

    # ------------------------------------------------------------------
    # FIM DE JOGO
    # ------------------------------------------------------------------
    def meta_cumprida(self):
        return (self.contagem["lata"] >= META_LATAS and
                self.contagem["saco"] >= META_SACOS)

    def verificar_fim(self):
        # A ordem importa: ser pego vem antes de tudo
        if self.tubarao.pegou_jogador():
            self.resultado = "captura"
        elif self.meta_cumprida():
            self.resultado = "vitoria"
            self.pontos += int(self.cronometro.restante) * PONTOS_BONUS_POR_SEGUNDO
        elif self.cronometro.acabou() or self.fase.chegou_ao_fim(self.jogador.metros):
            self.resultado = "derrota_tempo"

    # ------------------------------------------------------------------
    def desenhar(self, tela):
        # Ordem: fundo -> objetos (longe p/ perto) -> tubarão -> jogador -> HUD
        # (o tubarão vem antes do jogador para o jogador ficar "por cima")
        self.fase.desenhar_mar(tela, self.jogador.metros)
        self.fase.desenhar_objetos(tela, self.jogador.metros)
        self.tubarao.desenhar(tela)
        self.jogador.desenhar(tela)
        self.hud.desenhar(tela, self)
