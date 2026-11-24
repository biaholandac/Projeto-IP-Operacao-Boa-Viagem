"""
recursos.py — CARREGA IMAGENS, SONS, MÚSICAS E FONTES
=======================================================
Dono: Clara

Regra de ouro: SE UM ARQUIVO NÃO EXISTIR, O JOGO NÃO PODE QUEBRAR.
Enquanto o João não entrega os sprites, carregar_imagem deve devolver None e
o código desenha um retângulo colorido no lugar. Quando a imagem for colocada
em assets/imagens/, ela deve aparecer sozinha, sem mudar código.

Funções que os outros vão usar (não mude os nomes sem avisar o grupo!):
    iniciar_audio()                      -> liga o som (ou segue mudo)
    carregar_imagem("lata.png")          -> Surface ou None
    tocar_som("coleta.wav")              -> toca um efeito (se existir)
    tocar_musica("tensao.ogg")           -> troca a música de fundo (se existir)
    parar_musica()
    fonte(32)                            -> fonte de texto no tamanho 32
    desenhar_sprite(tela, imagem, x, y, largura, altura, cor)
        -> desenha a imagem (ou um retângulo da cor dada, se imagem for None)

Dicas: os.path.exists(caminho) diz se um arquivo existe; try/except
pygame.error evita que um arquivo estragado feche o jogo.
"""

import os
import pygame

# Pasta "assets" ao lado deste arquivo (funciona em qualquer computador)
PASTA_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
PASTA_IMAGENS = os.path.join(PASTA_ASSETS, "imagens")
PASTA_SONS = os.path.join(PASTA_ASSETS, "sons")

# "Cache": dicionários para guardar o que já foi carregado, para não ler o
# arquivo do disco de novo a cada quadro.
_imagens = {}
_sons = {}
_fontes = {}
_audio_ok = False       # vira True se o som ligar
_musica_atual = None    # nome da música tocando agora


def iniciar_audio():
    """Liga o sistema de som (pygame.mixer.init()).
    Se o computador não tiver som, avisa com print e o jogo segue mudo."""
    # TODO(Clara)
    pass


def carregar_imagem(nome):
    """Carrega assets/imagens/<nome>. Devolve None se o arquivo não existir."""
    # TODO(Clara)
    return None


def carregar_som(nome):
    """Carrega assets/sons/<nome>. Devolve None se não existir ou se não houver som."""
    # TODO(Clara)
    return None


def tocar_som(nome, volume=1.0):
    """Toca um efeito sonoro curto (coleta, batida, mergulho...)."""
    # TODO(Clara)
    pass


def tocar_musica(nome, volume=0.5):
    """Toca uma música de fundo repetindo. Se já for a música atual, não faz nada
    (ela é chamada 60x por segundo!)."""
    # TODO(Clara)
    pass


def parar_musica():
    """Para a música de fundo."""
    # TODO(Clara)
    pass


def fonte(tamanho):
    """Devolve uma fonte de texto. pygame.font.Font(None, tamanho) é a padrão."""
    # TODO(Clara)
    return None


def desenhar_sprite(tela, imagem, x, y, largura, altura, cor):
    """Desenha um objeto com a BASE no ponto (x, y) e o centro em x.

    - Se 'imagem' existir: estica a imagem para (largura, altura) e desenha.
    - Se for None: desenha um retângulo da 'cor' (provisório).
    Deve devolver o retângulo (pygame.Rect) ocupado na tela.
    Dica: um pygame.Rect tem o atributo midbottom (meio da base).
    """
    # TODO(Clara)
    return None
