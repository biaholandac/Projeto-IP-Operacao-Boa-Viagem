"""
hud.py — PLACAR, CONTADORES E CRONÔMETRO
Aluna: Beatriz Novo
"""

import pygame

from src.nucleo.config import *
from src.nucleo import recursos


class Cronometro:

    def __init__(self, limite):
        self.limite = limite
        self.restante = float(limite)
        
    def atualizar(self, dt):
        self.restante = max(0.0, self.restante - dt)

    def acabou(self):
        if self.restante <= 0.0:
            return True
        return False

    def texto(self):
        segundos = int(self.restante + 0.999)  # arredonda pra cima
        minutos = segundos // 60
        segundos = segundos % 60
        return f"{minutos}:{segundos:02d}"


class HUD:
    def __init__(self):
        self.fonte_grande = recursos.fonte(40)
        self.fonte = recursos.fonte(30)
        self.icone_lata = recursos.carregar_imagem("icone_lata.png")
        self.icone_saco = recursos.carregar_imagem("icone_saco.png")

    def _texto(self, tela, texto, x, y, cor=BRANCO, fonte=None):
        fonte = fonte or self.fonte
        sombra = fonte.render(texto, True, PRETO)
        tela.blit(sombra, (x + 2, y + 2))
        tela.blit(fonte.render(texto, True, cor), (x, y))

    #mede a distancia do tubarao p o personagem
    def _barra_tubarao(self, tela, tubarao):
        perigo = 1 - tubarao.distancia / TUBARAO_DISTANCIA_MAXIMA
        perigo = max(0.0, min(1.0, perigo))

        x = LARGURA - BARRA_TUBARAO_LARGURA - 15
        y = 58

        pygame.draw.rect(tela, PRETO, (x - 2, y - 2, BARRA_TUBARAO_LARGURA + 4, BARRA_TUBARAO_ALTURA + 4))
        pygame.draw.rect(tela, CINZA_ESCURO, (x, y, BARRA_TUBARAO_LARGURA, BARRA_TUBARAO_ALTURA))

        if tubarao.esta_perto():
            cor = VERMELHO
        elif perigo >= 0.4:
            cor = AMARELO
        else:
            cor = VERDE

        pygame.draw.rect(tela, cor, (x, y, int(BARRA_TUBARAO_LARGURA * perigo), BARRA_TUBARAO_ALTURA))

    #desenha icone + 0/6
    def _contador(self, tela, icone, cor_reserva, x, atual, meta, cor):
        recursos.desenhar_sprite(tela, icone, x + ICONE_TAMANHO // 2, 42,
                                 ICONE_TAMANHO, ICONE_TAMANHO, cor_reserva)
        
        self._texto(tela, f"{atual}/{meta}", x + ICONE_TAMANHO + 8, 14, cor)

    def desenhar(self, tela, partida):
        c = partida.contagem

        #faixa escura no topo para p o texto aparecer melhor
        fundo = pygame.Surface((LARGURA, 50), pygame.SRCALPHA)
        fundo.fill((0, 0, 0, 110))
        tela.blit(fundo, (0, 0))

        #contadores (verde = meta atingida)
        if c["lata"] >= META_LATAS:
            cor_lata = VERDE
        else:
            cor_lata = BRANCO

        if c["saco"] >= META_SACOS:
            cor_saco = VERDE
        else:
            cor_saco = BRANCO

        self._contador(tela, self.icone_lata, VERMELHO, 15, c["lata"], META_LATAS, cor_lata)
        self._contador(tela, self.icone_saco, BRANCO, 175, c["saco"], META_SACOS, cor_saco)
        self._texto(tela, f"Garrafas {c['garrafa']}", 335, 14)
        self._texto(tela, f"Pontos {partida.pontos}", 520, 14, AMARELO)

        #tempo (vermelho nos ultimos 20s)
        if partida.cronometro.restante < 20:
            cor_tempo = VERMELHO
        else:
            cor_tempo = BRANCO
        self._texto(tela, partida.cronometro.texto(), LARGURA - 95, 10, cor_tempo, self.fonte_grande)

        #barra de perigo tubarao
        self._barra_tubarao(tela, partida.tubarao)

        #avisos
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
