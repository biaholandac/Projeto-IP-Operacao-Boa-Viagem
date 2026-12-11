"""
config.py — CONSTANTES DO JOGO

Como usar em outro arquivo:
    from src.nucleo.config import *   # importa todas as constantes
    print(LARGURA)                    # 960
"""


# TELA

# largura janela, em px
LARGURA = 960
# altura janela, em px
ALTURA = 600
# quadros por segundo
FPS = 60                 
TITULO = "Operação Boa Viagem"

# FAIXAS E PERSPECTIVA

# numeradas 0, 1 e 2 (esquerda, meio, direita).
NUM_FAIXAS = 3
FAIXA_ESQUERDA = 0
FAIXA_MEIO = 1
FAIXA_DIREITA = 2

# x do centro da tela (meio)
CENTRO_X = LARGURA // 2
# y da linha do horizonte ("some" ao longe)
HORIZONTE_Y = 170        
# y da tela onde fica o jogador (perto da câmera)
JOGADOR_Y = 500
# pixels entre o centro de duas faixas, na altura do jogador
DISTANCIA_FAIXAS = 240
# (metros) quanto a câmera fica atrás do jogador
DISTANCIA_CAMERA = 14.0
# (metros) até onde à frente os objetos aparecem
DISTANCIA_VISIVEL = 90.0 

# REGRAS DA FASE

# segundos p cumprir a meta (40 segundos)
TEMPO_LIMITE = 40
META_LATAS = 3
META_SACOS = 3
# (metros) distância em que jogador e objeto colidem
ALCANCE_COLISAO = 1.0
# (metros) profundidade faixa quadriculada
LARGURA_LINHA_CHEGADA = 3.0
# quantos quadrados cabem na largura da pista
COLUNAS_LINHA_CHEGADA = 12    

# JOGADOR

# m/s
VELOCIDADE_NORMAL = 18.0
# garrafa de vidro: vel x 1.3
MULTIPLICADOR_TURBO = 1.3
# piche: vel x 0.75
MULTIPLICADOR_LENTIDAO = 0.75
DURACAO_TURBO = 3.0            
DURACAO_LENTIDAO = 3.0        
# seg debaixo dagua
DURACAO_MERGULHO = 0.8
# segs até poder mergulhar de novo
ESPERA_MERGULHO = 0.4
# (faixas por segundo) usado na animação de troca
VELOCIDADE_TROCA_FAIXA = 10.0  
# (pixels) quanto o jogador sobe e desce na água
BALANCO_AMPLITUDE = 3.0   
# quão rápido ele balança (ligado aos metros andados)
BALANCO_VELOCIDADE = 0.8  

# TUBARÃO

# "distancia" = quantos metros o tubarão está ATRÁS do jogador
TUBARAO_DISTANCIA_INICIAL = 25.0
TUBARAO_DISTANCIA_MAXIMA = 35.0
# abaixo disso: barbatana aparece + musica jaws
TUBARAO_DISTANCIA_PERIGO = 12.0
TUBARAO_VELOCIDADE = 18.2         
# metros que ele ganha quando o jogador bate na boia
TUBARAO_APROXIMA_BOIA = 10.0
# metros que ele perde quando o jogador coleta um item
TUBARAO_AFASTA_COLETA = 2.0       
# segs aparece início
TUBARAO_TEMPO_APARICAO = 3.0  
TUBARAO_Y_TELA = 560
TUBARAO_ALTURA_BARBATANA = 90
TUBARAO_CORPO_LARGURA = 200
TUBARAO_CORPO_ALTURA = 90    

# PONTUAÇÃO

PONTOS_LATA = 100
PONTOS_SACO = 100
PONTOS_GARRAFA = 50
# bônus por seg que sobrar no timer qnd vencer
PONTOS_BONUS_POR_SEGUNDO = 10     

# CORES (R, G, B)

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

#HUD

#lado dos icones de lata e saco (px)
ICONE_TAMANHO = 28
#largura da barra de perigo (px)
BARRA_TUBARAO_LARGURA = 200
#altura da barra de perigo (px)
BARRA_TUBARAO_ALTURA = 14
