"""
cenas_tubarao.py — CENA DE CAPTURA (derrota) e CENA DE VITÓRIA
=================================================================
Dono: Luiza

As duas cenas têm o tubarão como estrela, por isso ficam com a dona do tubarão:
    TelaCaptura -> o tubarão encostou no jogador (derrota)
    TelaVitoria -> mar limpo, o tubarão vai embora comendo peixes (vitória)

São telas como as de telas.py: HERDAM de Tela e reescrevem os mesmos 4 métodos
(ao_entrar, lidar_evento, atualizar, desenhar).
"""

import math
import random
import pygame

from config import *
from telas import Tela, texto_centralizado, texto_com_sombra, apertou, piscando, desenhar_cenario, ACEROLA, TINTA_NOITE, MAR, MAR_RASO
import recursos

CAPTURA_TEMPO_MORDIDA = 0.6
CAPTURA_ALCANCE_MORDIDA = 200
CAPTURA_DENTES = 12
CAPTURA_DENTE_ALTURA = 40

VITORIA_QUANTIDADE_PEIXES = 6
VITORIA_Y_TUBARAO = 120
VITORIA_VELOCIDADE_TUBARAO = 220
VITORIA_PEIXE_LARGURA = 30
VITORIA_PEIXE_ALTURA = 16


class TelaCaptura(Tela):
    def ao_entrar(self):
        super().ao_entrar()
        recursos.parar_musica()
        recursos.tocar_som("mordida.wav")

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN):
            self.jogo.mudar_estado("menu")
        elif apertou(evento, pygame.K_r):
            self.jogo.mudar_estado("intro")

    def desenhar_mandibulas(self, tela):
        progresso = min(self.tempo / CAPTURA_TEMPO_MORDIDA, 1.0)
        alcance = CAPTURA_ALCANCE_MORDIDA * progresso
        altura_mandibula = max(alcance - CAPTURA_DENTE_ALTURA, 0)
        pygame.draw.rect(tela, CINZA_ESCURO, (0, 0, LARGURA, altura_mandibula))
        pygame.draw.rect(tela, CINZA_ESCURO, (0, ALTURA - altura_mandibula, LARGURA, altura_mandibula))
        largura_dente = LARGURA / CAPTURA_DENTES
        for i in range(CAPTURA_DENTES):
            esquerda = i * largura_dente
            direita = esquerda + largura_dente
            meio = esquerda + largura_dente / 2
            dente_de_cima = [(esquerda, altura_mandibula), (direita, altura_mandibula), (meio, alcance)]
            dente_de_baixo = [(esquerda, ALTURA - altura_mandibula), (direita, ALTURA - altura_mandibula), (meio, ALTURA - alcance)]
            for dente in (dente_de_cima, dente_de_baixo):
                pygame.draw.polygon(tela, BRANCO, dente)
                pygame.draw.polygon(tela, TINTA_NOITE, dente, 3)

    def desenhar(self, tela):
        desenhar_cenario(tela, self.tempo, sujo=True)
        self.desenhar_mandibulas(tela)
        if self.tempo >= CAPTURA_TEMPO_MORDIDA:
            texto_com_sombra(tela, "O TUBARÃO TE PEGOU!", 52, ALTURA // 2, ACEROLA, TINTA_NOITE, 3)
            texto_centralizado(tela, f"Pontos: {self.jogo.partida.pontos}", 32, ALTURA - 120, BRANCO)
            if piscando(self.tempo):
                texto_centralizado(tela, "ENTER: menu   R: tentar de novo", 24, ALTURA - 60, BRANCO)


class TelaVitoria(Tela):
    """Vitória: o mar ficou limpo e o tubarão vai comer peixes."""

    def ao_entrar(self):
        super().ao_entrar()
        recursos.tocar_musica("vitoria.ogg")
        self.peixes = []
        for _ in range(VITORIA_QUANTIDADE_PEIXES):
            x = random.randint(300, LARGURA - 50)
            y = random.randint(VITORIA_Y_TUBARAO - 25, VITORIA_Y_TUBARAO + 25)
            velocidade = random.randint(20, 50)
            self.peixes.append([x, y, velocidade])
        self.tubarao_x = -TUBARAO_CORPO_LARGURA
        self.imagem_tubarao = recursos.carregar_imagem("tubarao_lado.png")
        self.imagem_peixe = recursos.carregar_imagem("peixe.png")

    def lidar_evento(self, evento):
        if apertou(evento, pygame.K_RETURN):
            self.jogo.mudar_estado("menu")

    def atualizar(self, dt):
        super().atualizar(dt)
        self.tubarao_x = self.tubarao_x + VITORIA_VELOCIDADE_TUBARAO * dt
        peixes_vivos = []
        for peixe in self.peixes:
            peixe[0] = peixe[0] + peixe[2] * dt
            if self.tubarao_x < peixe[0]:
                peixes_vivos.append(peixe)
        self.peixes = peixes_vivos

    def desenhar(self, tela):
        desenhar_cenario(tela, self.tempo, sujo=False)
        for peixe in self.peixes:
            if self.imagem_peixe is not None:
                imagem = pygame.transform.scale(self.imagem_peixe, (VITORIA_PEIXE_LARGURA, VITORIA_PEIXE_ALTURA))
                tela.blit(imagem, (peixe[0], peixe[1]))
            else:
                pygame.draw.ellipse(tela, LARANJA, (peixe[0], peixe[1], VITORIA_PEIXE_LARGURA, VITORIA_PEIXE_ALTURA))
        recursos.desenhar_sprite(tela, self.imagem_tubarao, self.tubarao_x, VITORIA_Y_TUBARAO + TUBARAO_CORPO_ALTURA // 2, TUBARAO_CORPO_LARGURA, TUBARAO_CORPO_ALTURA, CINZA_ESCURO)
        texto_com_sombra(tela, "O MAR ESTÁ LIMPO!", 60, 300, MAR, MAR_RASO, 4)
        texto_centralizado(tela, f"Pontos: {self.jogo.partida.pontos}", 32, 370, TINTA_NOITE)