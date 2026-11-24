"""
partida.py — UMA PARTIDA (do começo da fase até vencer ou perder)
===================================================================
Dono: Bia H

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

from config import *
from jogador import Jogador
from tubarao import Tubarao
from fase import Fase
from hud import HUD, Cronometro


class Partida:
    def __init__(self):
        # TODO(Bia H): criar cada parte: Jogador(), Tubarao(), Fase(),
        #      Cronometro(TEMPO_LIMITE) e HUD().
        self.jogador = None
        self.tubarao = None
        self.fase = None
        self.cronometro = None
        self.hud = None

        # Quantos itens de cada tipo foram coletados (exigência da disciplina!)
        self.contagem = {"lata": 0, "saco": 0, "garrafa": 0}
        self.pontos = 0
        self.batidas_em_boia = 0
        self.resultado = None   # None enquanto a partida está rolando

    # ------------------------------------------------------------------
    def lidar_evento(self, evento):
        """Recebe uma tecla e repassa para o jogador."""
        # TODO(Bia H)
        # TODO(Bia H, extra): tecla P para PAUSAR.
        pass

    def atualizar(self, dt):
        """Um quadro da partida.

        Deve: não fazer nada se a partida já acabou; senão, atualizar o
        cronômetro, o jogador e o tubarão, e depois chamar
        verificar_colisoes() e verificar_fim().
        """
        # TODO(Bia H)
        pass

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
        """Chamado por um Coletavel. Deve somar 1 em self.contagem[item.tipo],
        somar os pontos do item e afastar o tubarão (TUBARAO_AFASTA_COLETA)."""
        # TODO(Bia H)
        pass

    def bater_em_boia(self):
        """Chamado pela Boia. Deve contar a batida e aproximar o tubarão
        (TUBARAO_APROXIMA_BOIA)."""
        # TODO(Bia H)
        # TODO(Bia H, extra): tremer a tela por um instante quando bater.
        pass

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
