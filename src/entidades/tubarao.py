import pygame
from src.nucleo.config import *
from src.nucleo.perspectiva import projetar
from src.nucleo import recursos
class Tubarao:
    def __init__(self):
        #diretamente do config
        self.distancia = TUBARAO_DISTANCIA_INICIAL        
        self.tempo_em_jogo = 0.0    
        self.x_tela = 0.0            
        #botar as imagens de cla 
        self.imagem_corpo = recursos.carregar_imagem("tubarao.png")
        self.imagem_barbatana = recursos.carregar_imagem("barbatana.png")
       
    def esta_perto(self):
        # vai ser true se tiver chegando p usar na musiquinha e na barbabtana
        if self.distancia < TUBARAO_DISTANCIA_PERIGO:
            return True
        else:
            return False
    def pegou_jogador(self):
       #vai pegar se grudar e a distancia for 0 ou menor ne
        if self.distancia <= 0:
            return True
        else:
            return False
    def esta_aparecendo(self):
        if self.tempo_em_jogo < TUBARAO_TEMPO_APARICAO:
            return True
        #aqui vai ser p a gente saber se ta aparecendo e qd é p sair 
        else:
            return False

    def aproximar(self, metros):
        #tubarao ficando perto
        self.distancia = self.distancia - metros
        if self.distancia < 0:
            self.distancia = 0

    def afastar(self, metros):
        #tubarao ficando longe
        self.distancia = self.distancia + metros
        if self.distancia > TUBARAO_DISTANCIA_MAXIMA:
            self.distancia = TUBARAO_DISTANCIA_MAXIMA

    def atualizar(self, dt, jogador):
        self.tempo_em_jogo = self.tempo_em_jogo + dt
        diferenca = (jogador.velocidade() - TUBARAO_VELOCIDADE) * dt
        if diferenca > 0:
            self.afastar(diferenca)
        else:
            self.aproximar(-diferenca)
        posicao = projetar(jogador.posicao_visual, 0)
        self.x_tela = posicao[0]
        self.atualizar_musica()
    def atualizar_musica(self):  
        if self.esta_perto():
            recursos.tocar_musica("tensao.ogg")
        else:
            recursos.tocar_musica("tema.ogg")
    #montando o tubarao (embaixo)
    def proximidade(self):
        #esse daq é p eu conseguir desenhar a barbatana junto c a diminuicao distancia do tubarao e n me complicar kk
        valor = 1 - self.distancia / TUBARAO_DISTANCIA_PERIGO
        if valor < 0:
            valor = 0.0
        return valor
    def desenhar(self, tela):
        if self.esta_aparecendo():
            self.desenhar_corpo_inteiro(tela)
        else:
            if self.esta_perto():
                self.desenhar_barbatana(tela)

    def desenhar_corpo_inteiro(self, tela):
        progresso = self.tempo_em_jogo / TUBARAO_TEMPO_APARICAO
        if progresso < 0.5:
            subida = progresso * 2
        else:
            subida = (1 - progresso) * 2
        altura_visivel = TUBARAO_CORPO_ALTURA * subida
        topo = ALTURA - altura_visivel
        base = topo + TUBARAO_CORPO_ALTURA
        recursos.desenhar_sprite(tela, self.imagem_corpo, self.x_tela, base, TUBARAO_CORPO_LARGURA, TUBARAO_CORPO_ALTURA, CINZA_ESCURO) #cla precisa terminar pra pegar, agr n vai funcionar nada 

    def desenhar_barbatana(self, tela):
        proximidade = self.proximidade()
        altura = TUBARAO_ALTURA_BARBATANA * proximidade
        largura = altura / 2
        recursos.desenhar_sprite(tela, self.imagem_barbatana, self.x_tela, TUBARAO_Y_TELA, largura, altura, CINZA_ESCURO) #cla precisa terminar pra pegar, agr n vai funcionar nada 
