"""
hud.py — PLACAR, CONTADORES E CRONÔMETRO
==========================================
Dono: Integrante 6 (Base: loop, telas, HUD, timer)

HUD = "heads-up display": as informações desenhadas por cima do jogo.
Mostra: pontos, latas x/6, sacos x/6, garrafas, tempo restante e avisos.

O que JÁ FUNCIONA: cronômetro regressivo, todos os textos, tempo fica vermelho
no fim, aviso de turbo/lentidão/tubarão.
"""

import pygame

from config import *
import recursos


class Cronometro:
    """Conta o tempo de trás para frente: 120, 119, ... 0."""

    def __init__(self, limite):
        self.limite = limite
        self.restante = float(limite)

    def atualizar(self, dt):
        self.restante = max(0.0, self.restante - dt)

    def acabou(self):
        return self.restante <= 0

    def texto(self):
        """Formata como minutos:segundos, ex.: 1:05"""
        segundos = int(self.restante + 0.999)  # arredonda para cima (mostra 0:00 só no fim)
        return f"{segundos // 60}:{segundos % 60:02d}"


class HUD:
    def __init__(self):
        self.fonte_grande = recursos.fonte(40)
        self.fonte = recursos.fonte(30)
        self.icone_lata = recursos.carregar_imagem("icone_lata.png")
        self.icone_saco = recursos.carregar_imagem("icone_saco.png")

    def _texto(self, tela, texto, x, y, cor=BRANCO, fonte=None):
        """Escreve um texto com uma 'sombra' preta, para ler bem em cima do mar."""
        fonte = fonte or self.fonte
        sombra = fonte.render(texto, True, PRETO)
        tela.blit(sombra, (x + 2, y + 2))
        tela.blit(fonte.render(texto, True, cor), (x, y))

    def desenhar(self, tela, partida):
        c = partida.contagem

        # Faixa escura no topo para o texto aparecer melhor
        fundo = pygame.Surface((LARGURA, 50), pygame.SRCALPHA)
        fundo.fill((0, 0, 0, 110))
        tela.blit(fundo, (0, 0))

        # Contadores (cor verde quando a meta daquele item foi cumprida)
        cor_lata = VERDE if c["lata"] >= META_LATAS else BRANCO
        cor_saco = VERDE if c["saco"] >= META_SACOS else BRANCO
        self._texto(tela, f"Latas {c['lata']}/{META_LATAS}", 15, 14, cor_lata)
        self._texto(tela, f"Sacos {c['saco']}/{META_SACOS}", 175, 14, cor_saco)
        self._texto(tela, f"Garrafas {c['garrafa']}", 335, 14)
        self._texto(tela, f"Pontos {partida.pontos}", 520, 14, AMARELO)

        # Tempo (fica vermelho nos últimos 20 segundos)
        cor_tempo = VERMELHO if partida.cronometro.restante < 20 else BRANCO
        self._texto(tela, partida.cronometro.texto(), LARGURA - 95, 10, cor_tempo, self.fonte_grande)

        # Avisos no meio da tela
        jogador = partida.jogador
        avisos = []
        if partida.tubarao.esta_aparecendo():
            avisos.append(("Um tubarão está te seguindo! Limpe o mar!", VERMELHO))
        elif partida.tubarao.esta_perto():
            avisos.append(("O TUBARÃO ESTÁ PERTO!", VERMELHO))
        if jogador.tem_turbo():
            avisos.append(("TURBO!", VERDE))
        if jogador.tem_lentidao():
            avisos.append(("Piche! Você está lento...", CINZA))

        y = 62
        for texto, cor in avisos:
            largura_texto = self.fonte.size(texto)[0]
            self._texto(tela, texto, CENTRO_X - largura_texto // 2, y, cor)
            y += 30

        # TODO(Integrante 6 - Base): usar os ícones (self.icone_lata, self.icone_saco)
        #      ao lado dos números quando o Integrante 1 entregar as imagens.
        # TODO(Integrante 6 - Base): uma barrinha mostrando a distância do tubarão
        #      (use partida.tubarao.distancia e TUBARAO_DISTANCIA_MAXIMA).
