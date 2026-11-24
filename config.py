"""
config.py — CONSTANTES DO JOGO
================================
Dono: TODOS (combinem no grupo antes de mudar um valor!)

Este é o único arquivo que já vem preenchido: são só números combinados pelo
grupo. Os valores são um ponto de partida; ajustem jogando.

Aqui ficam todos os números "mágicos" do jogo: tamanho da tela, velocidades,
tempos, pontos e cores. Assim ninguém escreve 960 ou 120 espalhado pelo código:
todo mundo usa o nome da constante (ex.: LARGURA, TEMPO_LIMITE).

Para ajustar a dificuldade, quase sempre basta mudar um valor aqui.

Como usar em outro arquivo:
    from config import *          # importa todas as constantes
    print(LARGURA)                # 960
"""

# ---------------------------------------------------------------------------
# TELA
# ---------------------------------------------------------------------------
LARGURA = 960            # largura da janela, em pixels
ALTURA = 600             # altura da janela, em pixels
FPS = 60                 # quadros por segundo
TITULO = "Operação Boa Viagem"

# ---------------------------------------------------------------------------
# FAIXAS E PERSPECTIVA (vista de trás, estilo "corredor")
# ---------------------------------------------------------------------------
# As faixas são numeradas 0, 1 e 2 (esquerda, meio, direita).
NUM_FAIXAS = 3
FAIXA_ESQUERDA = 0
FAIXA_MEIO = 1
FAIXA_DIREITA = 2

CENTRO_X = LARGURA // 2  # x do centro da tela (faixa do meio)
HORIZONTE_Y = 170        # y da linha do horizonte (onde tudo "some" ao longe)
JOGADOR_Y = 500          # y da tela onde fica o jogador (perto da câmera)
DISTANCIA_FAIXAS = 240   # pixels entre o centro de duas faixas, na altura do jogador
DISTANCIA_CAMERA = 14.0  # (metros) quanto a câmera fica atrás do jogador
DISTANCIA_VISIVEL = 90.0 # (metros) até onde à frente os objetos aparecem

# ---------------------------------------------------------------------------
# REGRAS DA FASE
# ---------------------------------------------------------------------------
TEMPO_LIMITE = 120       # segundos para cumprir a meta (2 minutos)
META_LATAS = 6
META_SACOS = 6
ALCANCE_COLISAO = 1.0    # (metros) distância em que jogador e objeto "se tocam"
LARGURA_LINHA_CHEGADA = 3.0   # (metros) profundidade da faixa quadriculada
COLUNAS_LINHA_CHEGADA = 12    # quantos quadrados cabem na largura da pista

# ---------------------------------------------------------------------------
# JOGADOR
# ---------------------------------------------------------------------------
VELOCIDADE_NORMAL = 12.0       # metros por segundo
MULTIPLICADOR_TURBO = 1.5      # garrafa de vidro: velocidade x 1.5
MULTIPLICADOR_LENTIDAO = 0.6   # piche: velocidade x 0.6
DURACAO_TURBO = 3.0            # segundos
DURACAO_LENTIDAO = 3.0         # segundos
DURACAO_MERGULHO = 0.8         # segundos debaixo d'água
ESPERA_MERGULHO = 0.4          # segundos até poder mergulhar de novo
VELOCIDADE_TROCA_FAIXA = 10.0  # (faixas por segundo) usado na animação de troca

# ---------------------------------------------------------------------------
# TUBARÃO
# ---------------------------------------------------------------------------
# "distancia" = quantos metros o tubarão está ATRÁS do jogador. Se chegar a 0, pegou!
TUBARAO_DISTANCIA_INICIAL = 25.0
TUBARAO_DISTANCIA_MAXIMA = 35.0
TUBARAO_DISTANCIA_PERIGO = 12.0   # abaixo disso: barbatana aparece + música de tensão
TUBARAO_VELOCIDADE = 12.2         # um pouquinho mais rápido que o jogador normal
TUBARAO_APROXIMA_BOIA = 7.0       # metros que ele ganha quando o jogador bate na boia
TUBARAO_AFASTA_COLETA = 2.0       # metros que ele perde quando o jogador coleta um item
TUBARAO_TEMPO_APARICAO = 3.0      # segundos em que o tubarão aparece inteiro no início

# ---------------------------------------------------------------------------
# PONTUAÇÃO
# ---------------------------------------------------------------------------
PONTOS_LATA = 100
PONTOS_SACO = 100
PONTOS_GARRAFA = 50
PONTOS_BONUS_POR_SEGUNDO = 10     # bônus por segundo que sobrar no timer ao vencer

# ---------------------------------------------------------------------------
# CORES (R, G, B) — úteis para desenhar retângulos enquanto não há sprites
# ---------------------------------------------------------------------------
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (130, 130, 140)
CINZA_ESCURO = (70, 75, 85)
VERMELHO = (220, 50, 50)
AMARELO = (250, 210, 60)
LARANJA = (245, 140, 40)
VERDE = (60, 180, 90)
VERDE_GARRAFA = (40, 150, 110)
AZUL_CEU = (135, 200, 235)
AZUL_MAR = (30, 110, 170)
AZUL_MAR_FUNDO = (15, 60, 110)
AZUL_ESCURO = (10, 30, 60)
AREIA = (230, 210, 160)
