"""
telas.py — AS TELAS DO JOGO (menu, intro, jogo, derrota por tempo)
====================================================================
Dono: Lucia
(As telas de CAPTURA e VITÓRIA ficam em cenas_tubarao.py, da Luiza.)

Toda tela é uma classe FILHA de Tela e tem os mesmos 4 métodos:
    ao_entrar()            -> roda UMA vez quando a tela aparece
    lidar_evento(evento)   -> teclas apertadas
    atualizar(dt)          -> lógica, 60x por segundo
    desenhar(tela)         -> desenho, 60x por segundo

Para trocar de tela: self.jogo.mudar_estado("nome_da_tela")
Os nomes possíveis ficam em jogo.py (dicionário self.telas):
    "menu", "intro", "jogando", "vitoria", "captura", "derrota_tempo"
"""

import math
import pygame

from config import *
import recursos


def texto_centralizado(tela, texto, tamanho, y, cor=BRANCO):
    """Escreve um texto centralizado na horizontal, na altura y.
    Dica: recursos.fonte(tamanho).render(...) e get_rect(center=(CENTRO_X, y))."""
    # TODO(Lucia)
    pass


def apertou(evento, *teclas):
    """True se o evento for 'tecla apertada' (KEYDOWN) de uma das teclas dadas.
    Ex.: apertou(evento, pygame.K_RETURN, pygame.K_SPACE)."""
    # TODO(Lucia)
    return False


class Tela:
    """Classe-mãe: as telas filhas reescrevem só o que precisam."""

    def __init__(self, jogo):
        self.jogo = jogo     # referência ao Jogo, para poder trocar de tela
        self.tempo = 0.0     # segundos desde que a tela apareceu (bom para animações)

    def ao_entrar(self):
        """Zera o tempo da tela."""
        # TODO(Lucia)
        pass

    def lidar_evento(self, evento):
        pass

    def atualizar(self, dt):
        """Soma dt no tempo da tela."""
        # TODO(Lucia)
        pass

    def desenhar(self, tela):
        pass


# ----------------------------------------------------------------------
class TelaMenu(Tela):
    """Título do jogo. ENTER/ESPAÇO vai para a intro; ESC sai do jogo."""

    def ao_entrar(self):
        super().ao_entrar()
        # TODO(Lucia): tocar "menu.ogg"

    def lidar_evento(self, evento):
        # TODO(Lucia)
        pass

    def desenhar(self, tela):
        # TODO(Lucia): fundo, título "OPERAÇÃO BOA VIAGEM", "Aperte ENTER", nomes do grupo.
        pass


# ----------------------------------------------------------------------
class TelaIntro(Tela):
    """Conta a história e mostra os controles antes de começar.
    ENTER/ESPAÇO cria uma partida nova e vai para "jogando"; ESC volta ao menu."""

    def ao_entrar(self):
        super().ao_entrar()
        # TODO(Lucia): tocar "tema.ogg"

    def lidar_evento(self, evento):
        # TODO(Lucia)
        pass

    def desenhar(self, tela):
        # TODO(Lucia): história, meta (META_LATAS, META_SACOS, TEMPO_LIMITE) e controles.
        pass


# ----------------------------------------------------------------------
class TelaJogo(Tela):
    """A tela onde a partida acontece. Repassa tudo para self.jogo.partida."""

    def lidar_evento(self, evento):
        """ESC volta ao menu; o resto vai para self.jogo.partida.lidar_evento."""
        # TODO(Lucia)
        pass

    def atualizar(self, dt):
        """Atualiza a partida. Quando partida.resultado deixar de ser None,
        troca para a tela com esse nome ("vitoria", "captura" ou "derrota_tempo")."""
        super().atualizar(dt)
        # TODO(Lucia)

    def desenhar(self, tela):
        """Manda a partida se desenhar."""
        # TODO(Lucia)
        pass


# ----------------------------------------------------------------------
class TelaDerrotaTempo(Tela):
    """O tempo acabou: "o ecossistema não foi salvo" (sem tubarão).
    ENTER volta ao menu; R tenta de novo (vai para "intro")."""

    def ao_entrar(self):
        super().ao_entrar()
        # TODO(Lucia): tocar "derrota.ogg"

    def lidar_evento(self, evento):
        # TODO(Lucia)
        pass

    def desenhar(self, tela):
        # TODO(Lucia): mar sujo, a mensagem, a contagem de cada item e os pontos.
        pass
