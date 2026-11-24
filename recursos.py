"""
recursos.py — CARREGA IMAGENS, SONS, MÚSICAS E FONTES
=======================================================
Dono: Integrante 4 (Coletáveis + recursos)

Regra de ouro: SE UM ARQUIVO NÃO EXISTIR, O JOGO NÃO PODE QUEBRAR.
Enquanto o Integrante 1 (arte) não entrega os sprites, cada função aqui devolve
None e o código desenha um retângulo colorido no lugar. Quando a imagem for
colocada em assets/imagens/, ela aparece sozinha, sem mudar código.

Funções principais:
    carregar_imagem("lata.png")          -> Surface ou None
    tocar_som("coleta.wav")              -> toca um efeito (se existir)
    tocar_musica("tensao.ogg")           -> troca a música de fundo (se existir)
    fonte(32)                            -> fonte de texto no tamanho 32
    desenhar_sprite(tela, imagem, x, y, largura, altura, cor)
        -> desenha a imagem (ou um retângulo da cor dada, se imagem for None)
"""

import os
import pygame

# Pasta "assets" ao lado deste arquivo (funciona em qualquer computador)
PASTA_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
PASTA_IMAGENS = os.path.join(PASTA_ASSETS, "imagens")
PASTA_SONS = os.path.join(PASTA_ASSETS, "sons")

# "Cache": guarda o que já foi carregado para não ler o arquivo de novo a cada quadro
_imagens = {}
_sons = {}
_fontes = {}
_audio_ok = False
_musica_atual = None


def iniciar_audio():
    """Liga o sistema de som. Se o computador não tiver som, o jogo segue mudo."""
    global _audio_ok
    try:
        pygame.mixer.init()
        _audio_ok = True
    except pygame.error as erro:
        print(f"[aviso] Som desativado: {erro}")
        _audio_ok = False


def carregar_imagem(nome):
    """Carrega assets/imagens/<nome>. Devolve None se o arquivo não existir."""
    if nome in _imagens:
        return _imagens[nome]

    imagem = None
    caminho = os.path.join(PASTA_IMAGENS, nome)
    if os.path.exists(caminho):
        try:
            imagem = pygame.image.load(caminho)
            # convert_alpha deixa o desenho mais rápido (só funciona com a janela aberta)
            if pygame.display.get_surface() is not None:
                imagem = imagem.convert_alpha()
        except pygame.error as erro:
            print(f"[aviso] Não consegui abrir {caminho}: {erro}")
            imagem = None

    _imagens[nome] = imagem
    return imagem


def carregar_som(nome):
    """Carrega assets/sons/<nome>. Devolve None se não existir ou se não houver som."""
    if not _audio_ok:
        return None
    if nome in _sons:
        return _sons[nome]

    som = None
    caminho = os.path.join(PASTA_SONS, nome)
    if os.path.exists(caminho):
        try:
            som = pygame.mixer.Sound(caminho)
        except pygame.error as erro:
            print(f"[aviso] Não consegui abrir {caminho}: {erro}")
    _sons[nome] = som
    return som


def tocar_som(nome, volume=1.0):
    """Toca um efeito sonoro curto (coleta, batida, mergulho...)."""
    som = carregar_som(nome)
    if som is not None:
        som.set_volume(volume)
        som.play()


def tocar_musica(nome, volume=0.5):
    """Toca uma música de fundo em repetição. Se já for a música atual, não faz nada."""
    global _musica_atual
    if nome == _musica_atual:
        return
    _musica_atual = nome  # marca mesmo se faltar o arquivo, para não tentar de novo a cada quadro
    if not _audio_ok:
        return
    caminho = os.path.join(PASTA_SONS, nome)
    if not os.path.exists(caminho):
        pygame.mixer.music.stop()
        return
    try:
        pygame.mixer.music.load(caminho)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1)  # -1 = repetir para sempre
    except pygame.error as erro:
        print(f"[aviso] Não consegui tocar {caminho}: {erro}")
    # TODO(Integrante 4 - Recursos): usar pygame.mixer.music.fadeout / play(fade_ms=...)
    #      para a troca entre música normal e música de tensão ficar suave.


def parar_musica():
    global _musica_atual
    _musica_atual = None
    if _audio_ok:
        pygame.mixer.music.stop()


def fonte(tamanho):
    """Devolve uma fonte de texto. None = fonte padrão do pygame (sempre existe)."""
    if tamanho not in _fontes:
        # TODO(Integrante 4 - Recursos): se o grupo escolher uma fonte pixel art (.ttf),
        #      coloque em assets/ e carregue aqui com pygame.font.Font(caminho, tamanho).
        _fontes[tamanho] = pygame.font.Font(None, tamanho)
    return _fontes[tamanho]


def desenhar_sprite(tela, imagem, x, y, largura, altura, cor):
    """Desenha um objeto com a BASE no ponto (x, y) e o centro em x.

    - Se 'imagem' existir: estica a imagem para (largura, altura) e desenha.
    - Se for None: desenha um retângulo arredondado da 'cor' (placeholder).
    Devolve o retângulo (pygame.Rect) ocupado na tela.
    """
    largura = max(1, int(largura))
    altura = max(1, int(altura))
    retangulo = pygame.Rect(0, 0, largura, altura)
    retangulo.midbottom = (int(x), int(y))

    if imagem is not None:
        tela.blit(pygame.transform.scale(imagem, (largura, altura)), retangulo)
    else:
        pygame.draw.rect(tela, cor, retangulo, border_radius=max(1, largura // 6))
    return retangulo
