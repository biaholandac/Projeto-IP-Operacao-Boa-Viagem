"""
telas.py — AS TELAS DO JOGO (menu, intro, jogo, derrota por tempo)
====================================================================
Dono: Integrante 6 (Base: loop, telas, HUD, timer)
(As telas de CAPTURA e VITÓRIA ficam em cenas_tubarao.py, do Integrante 3.)

Toda tela é uma classe filha de Tela e tem os mesmos 4 métodos:
    ao_entrar()            -> roda UMA vez quando a tela aparece
    lidar_evento(evento)   -> teclas apertadas
    atualizar(dt)          -> lógica, 60x por segundo
    desenhar(tela)         -> desenho, 60x por segundo

Para trocar de tela: self.jogo.mudar_estado("nome_da_tela")
Os nomes possíveis estão em jogo.py (dicionário self.telas).
"""

import math
import pygame

from config import *
import recursos


def texto_centralizado(tela, texto, tamanho, y, cor=BRANCO):
    """Escreve um texto centralizado na horizontal, na altura y."""
    imagem = recursos.fonte(tamanho).render(texto, True, cor)
    retangulo = imagem.get_rect(center=(CENTRO_X, y))
    tela.blit(imagem, retangulo)


def apertou(evento, *teclas):
    """True se o evento for uma das teclas, ex.: apertou(evento, pygame.K_RETURN)."""
    return evento.type == pygame.KEYDOWN and evento.key in teclas


class Tela:
    """Classe-mãe: as telas filhas reescrevem só o que precisam."""

    def __init__(self, jogo):
        self.jogo = jogo     # referência ao Jogo, para poder trocar de tela
        self.tempo = 0.0     # segundos desde que a tela apareceu (bom para animações)

    def ao_entrar(self):
        self.tempo = 0.0

    def lidar_evento(self, evento):
        pass

    def atualizar(self, dt):
        self.tempo += dt

    def desenhar(self, tela):
        pass


# ----------------------------------------------------------------------
class TelaMenu(Tela):
    def ao_entrar(self):
        super().ao_entrar()
        recursos.tocar_musica("menu.ogg")

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN, pygame.K_SPACE):
            self.jogo.mudar_estado("intro")
        elif apertou(evento, pygame.K_ESCAPE):
            self.jogo.sair()

    def desenhar(self, tela):
        tela.fill(AZUL_MAR)
        texto_centralizado(tela, "OPERAÇÃO", 70, 170, AMARELO)
        texto_centralizado(tela, "BOA VIAGEM", 90, 240, AMARELO)
        # Texto piscando (aparece metade do tempo)
        if int(self.tempo * 2) % 2 == 0:
            texto_centralizado(tela, "Aperte ENTER para começar", 36, 380)
        texto_centralizado(tela, "ESC para sair", 26, 430, AREIA)
        # TODO(Integrante 6 - Base): usar uma imagem de fundo do Integrante 1
        #      (ex.: recursos.carregar_imagem("fundo_menu.png")) e os nomes do grupo.


# ----------------------------------------------------------------------
class TelaIntro(Tela):
    """Conta a história e mostra os controles antes de começar."""

    def ao_entrar(self):
        super().ao_entrar()
        recursos.tocar_musica("tema.ogg")

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN, pygame.K_SPACE):
            self.jogo.nova_partida()
            self.jogo.mudar_estado("jogando")
        elif apertou(evento, pygame.K_ESCAPE):
            self.jogo.mudar_estado("menu")

    def desenhar(self, tela):
        tela.fill(AZUL_MAR_FUNDO)
        linhas = [
            ("O mar de Boa Viagem está cheio de lixo...", 34, BRANCO),
            ("e um tubarão está de olho em você!", 34, VERMELHO),
            ("", 20, BRANCO),
            (f"Colete {META_LATAS} latas e {META_SACOS} sacos plásticos em "
             f"{TEMPO_LIMITE // 60} minutos.", 30, AMARELO),
            ("Garrafa de vidro = TURBO.   Piche = lentidão.", 28, AREIA),
            ("Bater na boia deixa o tubarão mais perto.", 28, AREIA),
            ("", 20, BRANCO),
            # (a fonte padrão não tem o desenho de setas, por isso escrevemos por extenso)
            ("Setas ESQUERDA/DIREITA: trocar de faixa", 30, BRANCO),
            ("Seta PARA BAIXO ou ESPAÇO: mergulhar", 30, BRANCO),
        ]
        y = 120
        for texto, tamanho, cor in linhas:
            if texto:
                texto_centralizado(tela, texto, tamanho, y, cor)
            y += 42

        # Barbatana passando de um lado para o outro (animação simples)
        x = CENTRO_X + math.sin(self.tempo * 1.5) * 300
        pygame.draw.polygon(tela, CINZA, [(x - 25, 535), (x + 30, 535), (x + 5, 490)])

        if int(self.tempo * 2) % 2 == 0:
            texto_centralizado(tela, "ENTER para mergulhar nessa missão", 30, 572, BRANCO)
        # TODO(Integrante 6 - Base): o roteiro da intro pode ser feito pelo
        #      Integrante 1; aqui é só trocar os textos.


# ----------------------------------------------------------------------
class TelaJogo(Tela):
    """A tela onde a partida acontece. Só repassa tudo para self.jogo.partida."""

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_ESCAPE):
            self.jogo.mudar_estado("menu")
            return
        self.jogo.partida.lidar_evento(evento)

    def atualizar(self, dt):
        super().atualizar(dt)
        partida = self.jogo.partida
        partida.atualizar(dt)
        if partida.resultado is not None:
            # "vitoria", "captura" ou "derrota_tempo" são também nomes de telas!
            self.jogo.mudar_estado(partida.resultado)

    def desenhar(self, tela):
        self.jogo.partida.desenhar(tela)


# ----------------------------------------------------------------------
class TelaDerrotaTempo(Tela):
    """O tempo acabou: o ecossistema não foi salvo (sem tubarão)."""

    def ao_entrar(self):
        super().ao_entrar()
        recursos.tocar_musica("derrota.ogg")

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN, pygame.K_SPACE):
            self.jogo.mudar_estado("menu")
        elif apertou(evento, pygame.K_r):
            self.jogo.mudar_estado("intro")

    def desenhar(self, tela):
        tela.fill((60, 70, 60))   # mar "sujo", esverdeado
        texto_centralizado(tela, "O tempo acabou...", 60, 170, BRANCO)
        texto_centralizado(tela, "O ecossistema não foi salvo.", 44, 240, VERMELHO)

        c = self.jogo.partida.contagem
        texto_centralizado(tela, f"Latas: {c['lata']}/{META_LATAS}    "
                                 f"Sacos: {c['saco']}/{META_SACOS}    "
                                 f"Garrafas: {c['garrafa']}", 32, 330, AREIA)
        texto_centralizado(tela, f"Pontos: {self.jogo.partida.pontos}", 32, 370, AMARELO)
        texto_centralizado(tela, "R = tentar de novo    ENTER = menu", 30, 470)
        # TODO(Integrante 6 - Base): desenhar lixo boiando e peixes tristes
        #      (imagens do Integrante 1) para a tela ficar mais bonita.
