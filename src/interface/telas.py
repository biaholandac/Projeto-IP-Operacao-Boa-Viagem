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
import random
import pygame

from src.nucleo.config import *
from src.nucleo import recursos


TINTA_NOITE = (21, 23, 45)
MAR_FUNDO = (19, 80, 107)
MAR = (24, 103, 109)
MAR_RASO = (59, 188, 156)
ESPUMA = (184, 242, 230)
CEU = (94, 188, 236)
AREIA_SOMBRA = (201, 154, 91)
AREIA_CLARA = (233, 206, 143)
PAPEL = (255, 244, 224)
SOL = (255, 201, 60)
POENTE = (242, 134, 46)
ACEROLA = (202, 17, 44)
BARRO = (122, 59, 46)

PIXEL = 3
BASE_L = LARGURA // PIXEL
BASE_A = ALTURA // PIXEL

NOMES_DO_GRUPO = ("Beatriz Novo · Beatriz Holanda · Clara Galamba · "
                  "João Marcelo Casado · Luiza Severo · Maria Lúcia Fragoso")


def texto_centralizado(tela, texto, tamanho, y, cor=BRANCO):
    """Escreve um texto centralizado na horizontal, na altura y.
    Dica: recursos.fonte(tamanho).render(...) e get_rect(center=(CENTRO_X, y))."""
    fonte = recursos.fonte(tamanho)
    if fonte is None:
        return None
    imagem = fonte.render(texto, True, cor)
    retangulo = imagem.get_rect(center=(CENTRO_X, y))
    tela.blit(imagem, retangulo)
    return retangulo


def texto_com_sombra(tela, texto, tamanho, y, cor, cor_sombra, deslocamento=3):
    fonte = recursos.fonte(tamanho)
    if fonte is None:
        return None
    sombra = fonte.render(texto, True, cor_sombra)
    frente = fonte.render(texto, True, cor)
    retangulo = frente.get_rect(center=(CENTRO_X, y))
    tela.blit(sombra, retangulo.move(deslocamento, deslocamento))
    tela.blit(frente, retangulo)
    return retangulo


def apertou(evento, *teclas):
    """True se o evento for 'tecla apertada' (KEYDOWN) de uma das teclas dadas.
    Ex.: apertou(evento, pygame.K_RETURN, pygame.K_SPACE)."""
    return evento.type == pygame.KEYDOWN and evento.key in teclas


def piscando(tempo, vezes_por_segundo=2):
    return int(tempo * vezes_por_segundo) % 2 == 0


def _escadinha(semente, base, variacao, minimo=None):
    sorteio = random.Random(semente)
    alturas = []
    y = base
    while len(alturas) < BASE_L * 2:
        trecho = sorteio.randint(3, 7)
        alturas += [y] * trecho
        y += sorteio.choice([-1, 0, 1])
        y = max(base - variacao, min(base + variacao, y))
    alturas = alturas[:BASE_L * 2]
    if minimo is not None:
        for i in range(len(alturas)):
            alturas[i] = max(alturas[i], minimo[i] + 2)
    return alturas


ALTURA_CEU = 14
BORDA_MAR = _escadinha(0, 20, 2)
BORDA_MAR_RASO = _escadinha(1, 30, 3, BORDA_MAR)
BORDA_ESPUMA = _escadinha(2, 44, 3, BORDA_MAR_RASO)
BORDA_AREIA_MOLHADA = _escadinha(3, 50, 2, BORDA_ESPUMA)
BORDA_AREIA = _escadinha(4, 57, 2, BORDA_AREIA_MOLHADA)
BORDA_PAPEL = _escadinha(5, 64, 2, BORDA_AREIA)

_sorteio = random.Random(7)
ESPUMAS_SOLTAS = [(_sorteio.randrange(BASE_L * 2), _sorteio.randrange(ALTURA_CEU + 2, 40),
                   _sorteio.choice([2, 3, 4])) for _ in range(18)]

LIXO = [(30, 22, "lata"), (85, 34, "saco"), (140, 26, "oleo"), (200, 38, "lata"),
        (255, 20, "saco"), (300, 33, "oleo"), (60, 54, "lata"), (120, 60, "oleo"),
        (180, 56, "saco"), (240, 60, "lata"), (290, 57, "oleo"), (15, 60, "saco"),
        (100, 59, "lata"), (220, 58, "saco"), (310, 60, "lata")]


def _faixa(base, cor, bordas, passo):
    for x in range(BASE_L):
        y = bordas[(x + passo) % len(bordas)]
        pygame.draw.line(base, cor, (x, y), (x, BASE_A))


def _desenhar_lixo(base, x, y, tipo):
    if tipo == "lata":
        pygame.draw.rect(base, TINTA_NOITE, (x - 1, y - 1, 5, 6))
        pygame.draw.rect(base, ACEROLA, (x, y, 3, 4))
        pygame.draw.rect(base, PAPEL, (x, y + 1, 3, 1))
    elif tipo == "saco":
        pygame.draw.rect(base, TINTA_NOITE, (x - 1, y - 1, 6, 6))
        pygame.draw.rect(base, PAPEL, (x, y, 4, 4))
        pygame.draw.rect(base, ESPUMA, (x + 1, y + 1, 2, 2))
    else:
        pygame.draw.rect(base, TINTA_NOITE, (x, y, 7, 2))
        pygame.draw.rect(base, TINTA_NOITE, (x + 1, y - 1, 4, 1))


def desenhar_cenario(tela, tempo, sujo=False):
    base = pygame.Surface((BASE_L, BASE_A))
    passo = int(tempo * 4)

    if sujo:
        cor_ceu, cor_fundo, cor_mar, cor_raso, cor_espuma = CINZA, TINTA_NOITE, MAR_FUNDO, MAR, AREIA_SOMBRA
    else:
        cor_ceu, cor_fundo, cor_mar, cor_raso, cor_espuma = CEU, MAR_FUNDO, MAR, MAR_RASO, ESPUMA

    base.fill(cor_ceu)
    if not sujo:
        pygame.draw.rect(base, POENTE, (271, 2, 12, 12))
        pygame.draw.rect(base, SOL, (272, 3, 10, 10))

    pygame.draw.rect(base, cor_fundo, (0, ALTURA_CEU, BASE_L, BASE_A))
    _faixa(base, cor_mar, BORDA_MAR, passo // 3)
    _faixa(base, cor_raso, BORDA_MAR_RASO, passo // 2)
    _faixa(base, cor_espuma, BORDA_ESPUMA, passo)
    _faixa(base, AREIA_SOMBRA if not sujo else BARRO, BORDA_AREIA_MOLHADA, 0)
    _faixa(base, AREIA_CLARA, BORDA_AREIA, 0)
    _faixa(base, PAPEL, BORDA_PAPEL, 0)

    if not sujo:
        for x, y, comprimento in ESPUMAS_SOLTAS:
            xx = (x - passo // 2) % (BASE_L * 2)
            if xx < BASE_L and y < BORDA_MAR_RASO[xx % len(BORDA_MAR_RASO)] - 1:
                pygame.draw.line(base, ESPUMA, (xx, y), (xx + comprimento, y))

    if sujo:
        for x, y, tipo in LIXO:
            _desenhar_lixo(base, x, y, tipo)

    tela.blit(pygame.transform.scale(base, (LARGURA, ALTURA)), (0, 0))


_logo_cache = {}


def desenhar_logo(tela, centro_x, centro_y, largura):
    imagem = recursos.carregar_imagem("logo.png")
    if imagem is None:
        texto_com_sombra(tela, "OPERAÇÃO:", 72, centro_y - 32, CEU, TINTA_NOITE, 4)
        texto_com_sombra(tela, "BOA VIAGEM", 64, centro_y + 30, MAR_RASO, MAR, 4)
        return
    if largura not in _logo_cache:
        altura = int(imagem.get_height() * largura / imagem.get_width())
        _logo_cache[largura] = pygame.transform.smoothscale(imagem, (largura, altura))
    logo = _logo_cache[largura]
    tela.blit(logo, logo.get_rect(center=(centro_x, centro_y)))


def caixa(tela, x, y, largura, altura, cor_fundo=AREIA_CLARA):
    pygame.draw.rect(tela, TINTA_NOITE, (x, y, largura, altura))
    pygame.draw.rect(tela, cor_fundo, (x + 3, y + 3, largura - 6, altura - 6))


def _caixas_com_numeros(tela, itens, y, largura_caixa, espaco, tamanho_numero):
    x = CENTRO_X - (len(itens) * largura_caixa + (len(itens) - 1) * espaco) // 2
    fonte_numero = recursos.fonte(tamanho_numero)
    fonte_legenda = recursos.fonte(24)
    for numero, legenda in itens:
        caixa(tela, x, y, largura_caixa, 82)
        if fonte_numero and fonte_legenda:
            img = fonte_numero.render(numero, True, TINTA_NOITE)
            tela.blit(img, img.get_rect(center=(x + largura_caixa // 2, y + 29)))
            img = fonte_legenda.render(legenda, True, BARRO)
            tela.blit(img, img.get_rect(center=(x + largura_caixa // 2, y + 63)))
        x += largura_caixa + espaco


class Tela:
    """Classe-mãe: as telas filhas reescrevem só o que precisam."""

    def __init__(self, jogo):
        self.jogo = jogo     # referência ao Jogo, para poder trocar de tela
        self.tempo = 0.0     # segundos desde que a tela apareceu (bom para animações)

    def ao_entrar(self):
        """Zera o tempo da tela."""
        self.tempo = 0.0

    def lidar_evento(self, evento):
        pass

    def atualizar(self, dt):
        """Soma dt no tempo da tela."""
        self.tempo += dt

    def desenhar(self, tela):
        pass


# ----------------------------------------------------------------------
class TelaMenu(Tela):
    """Título do jogo. ENTER/ESPAÇO vai para a intro; ESC sai do jogo."""

    def ao_entrar(self):
        super().ao_entrar()
        recursos.tocar_musica("menu.ogg")

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN, pygame.K_SPACE):
            self.jogo.mudar_estado("intro")
        elif apertou(evento, pygame.K_ESCAPE):
            self.jogo.sair()

    def desenhar(self, tela):
        desenhar_cenario(tela, self.tempo)
        boiando = int(math.sin(self.tempo * 2) * 4)
        desenhar_logo(tela, CENTRO_X, 370 + boiando, 560)
        if piscando(self.tempo):
            texto_centralizado(tela, "Aperte ENTER para começar", 36, 525, TINTA_NOITE)
        texto_centralizado(tela, NOMES_DO_GRUPO, 16, 578, MAR_FUNDO)


# ----------------------------------------------------------------------
class TelaIntro(Tela):
    """Conta a história e mostra os controles antes de começar.
    ENTER/ESPAÇO cria uma partida nova e vai para "jogando"; ESC volta ao menu."""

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
        desenhar_cenario(tela, self.tempo)

        texto_centralizado(tela, "A MISSÃO", 52, 232, TINTA_NOITE)
        texto_centralizado(tela, "O mar de Boa Viagem está cheio de lixo, e um tubarão está de olho em você.",
                           26, 268, MAR_FUNDO)
        texto_centralizado(tela, "Surfe pelas três faixas, recolha o lixo e não deixe ele te alcançar.",
                           26, 292, MAR_FUNDO)

        minutos = TEMPO_LIMITE // 60
        segundos = TEMPO_LIMITE % 60
        metas = [(f"{META_LATAS}", "latas"),
                 (f"{META_SACOS}", "sacos"),
                 (f"{minutos}:{segundos:02d}", "de tempo")]
        _caixas_com_numeros(tela, metas, 318, 180, 24, 48)

        controles = [("SETAS ou A / D", "trocar de faixa"),
                     ("BAIXO, ESPAÇO ou S", "mergulhar (passa por baixo da boia)"),
                     ("P", "pausar"),
                     ("ESC", "voltar ao menu")]
        fonte_tecla = recursos.fonte(24)
        y = 430
        for tecla, acao in controles:
            if fonte_tecla:
                img = fonte_tecla.render(tecla, True, TINTA_NOITE)
                tela.blit(img, img.get_rect(midright=(CENTRO_X - 12, y)))
                img = fonte_tecla.render(acao, True, MAR_FUNDO)
                tela.blit(img, img.get_rect(midleft=(CENTRO_X + 12, y)))
            y += 26

        if piscando(self.tempo):
            texto_centralizado(tela, "ENTER: começar     ESC: voltar", 30, 560, TINTA_NOITE)


# ----------------------------------------------------------------------
class TelaJogo(Tela):
    """A tela onde a partida acontece. Repassa tudo para self.jogo.partida."""

    def lidar_evento(self, evento):
        """ESC volta ao menu; o resto vai para self.jogo.partida.lidar_evento."""
        if apertou(evento, pygame.K_ESCAPE):
            self.jogo.mudar_estado("menu")
        else:
            self.jogo.partida.lidar_evento(evento)

    def atualizar(self, dt):
        """Atualiza a partida. Quando partida.resultado deixar de ser None,
        troca para a tela com esse nome ("vitoria", "captura" ou "derrota_tempo")."""
        super().atualizar(dt)
        partida = self.jogo.partida
        partida.atualizar(dt)
        if partida.resultado is not None:
            self.jogo.mudar_estado(partida.resultado)

    def desenhar(self, tela):
        """Manda a partida se desenhar."""
        tela.fill(MAR)
        partida = self.jogo.partida
        partida.desenhar(tela)
        if partida.pausado:
            escuro = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
            escuro.fill((21, 23, 45, 150))
            tela.blit(escuro, (0, 0))
            texto_com_sombra(tela, "PAUSA", 80, ALTURA // 2 - 20, PAPEL, TINTA_NOITE, 4)
            texto_centralizado(tela, "Aperte P para continuar", 30, ALTURA // 2 + 40, ESPUMA)


# ----------------------------------------------------------------------
class TelaDerrotaTempo(Tela):
    """O tempo acabou: "o ecossistema não foi salvo" (sem tubarão).
    ENTER volta ao menu; R tenta de novo (vai para "intro")."""

    def ao_entrar(self):
        super().ao_entrar()
        recursos.tocar_musica("derrota.ogg")

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN):
            self.jogo.mudar_estado("menu")
        elif apertou(evento, pygame.K_r):
            self.jogo.mudar_estado("intro")

    def desenhar(self, tela):
        desenhar_cenario(tela, self.tempo, sujo=True)

        texto_com_sombra(tela, "O TEMPO ACABOU!", 64, 240, ACEROLA, TINTA_NOITE, 3)
        texto_centralizado(tela, "O ecossistema não foi salvo.", 32, 285, TINTA_NOITE)

        partida = self.jogo.partida
        contagem = partida.contagem
        itens = [(f"{contagem['lata']}/{META_LATAS}", "latas"),
                 (f"{contagem['saco']}/{META_SACOS}", "sacos"),
                 (f"{contagem['garrafa']}", "garrafas")]
        _caixas_com_numeros(tela, itens, 315, 170, 20, 44)

        texto_centralizado(tela, f"PONTOS: {partida.pontos}", 44, 440, TINTA_NOITE)

        if piscando(self.tempo):
            texto_centralizado(tela, "ENTER: menu     R: tentar de novo", 30, 530, TINTA_NOITE)
