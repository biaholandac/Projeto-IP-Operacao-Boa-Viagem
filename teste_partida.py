import pygame
pygame.init()
pygame.display.set_mode((960, 600))

from src.nucleo.partida import Partida

p = Partida()
print("criou a partida:", p.jogador, p.tubarao)

# 2 segundos de jogo
for i in range(120):
    p.atualizar(1 / 60)
print("tubarão está a", p.tubarao.distancia, "metros")

class ItemFalso:          # finge ser uma lata
    tipo = "lata"
    pontos = 100

p2 = Partida()            # partida nova: tubarão começa a 25 metros
p2.registrar_coleta(ItemFalso())
print("depois da coleta:", p2.tubarao.distancia)   # esperado: 27.0
p2.bater_em_boia()
print("depois da boia:", p2.tubarao.distancia)     # esperado: 20.0
print(p2.contagem, p2.pontos, p2.batidas_em_boia)

class ObjetoFalso:
    faixa = 0
    metro = 0.5
    ativo = True
    tipo = "lata"
    pontos = 100
    def ao_colidir(self, partida):
        print("colidiu!")
        self.ativo = False
        partida.registrar_coleta(self)

p3 = Partida()
p3.fase.objetos.append(ObjetoFalso())
p3.verificar_colisoes()
p3.verificar_colisoes()
print(p3.contagem)