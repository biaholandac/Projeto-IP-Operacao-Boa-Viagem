"""
objeto_mar.py — CLASSE-MÃE DE TUDO QUE FICA PARADO NO MAR
===========================================================
Dono: Integrante 5 (Mundo: obstáculos + fase)

Latas, sacos, garrafas, boias e piche têm muita coisa em comum:
    - uma faixa (0, 1, 2) e uma posição fixa na pista (em metros)
    - um jeito de se desenhar com perspectiva
    - algo que acontece quando o jogador encosta neles

Então criamos UMA classe-mãe (ObjetoDoMar) com o que é comum, e as classes-filhas
(Lata, Boia, ...) HERDAM dela e só mudam o que é diferente. Isso é HERANÇA (POO).

Cada filha reescreve o método ao_colidir(partida) do seu jeito: a partida chama
o MESMO método em qualquer objeto, sem saber se é lata ou boia. Isso é
POLIMORFISMO (POO). :)

Para criar um tipo novo, basta:
    class MeuObjeto(ObjetoDoMar):
        cor = VERDE
        nome_imagem = "meu_objeto.png"
        def ao_colidir(self, partida):
            ...
"""

from config import *
from perspectiva import projetar
import recursos


class ObjetoDoMar:
    # Atributos de CLASSE: valores padrão que as filhas podem trocar
    tipo = "objeto"           # nome curto ("lata", "boia"...)
    cor = BRANCO              # cor do retângulo provisório
    nome_imagem = None        # arquivo em assets/imagens/ (ex.: "lata.png")
    largura = 40              # tamanho em pixels quando está na altura do jogador
    altura = 40

    def __init__(self, faixa, metro):
        self.faixa = faixa    # 0, 1 ou 2
        self.metro = metro    # posição fixa na pista (metros desde o início)
        self.ativo = True     # pode colidir? (vira False depois de coletado/atingido)
        self.visivel = True   # deve ser desenhado?
        self.imagem = recursos.carregar_imagem(self.nome_imagem) if self.nome_imagem else None

    def ao_colidir(self, partida):
        """O que acontece quando o jogador encosta. As filhas reescrevem isso."""
        pass

    def desenhar(self, tela, z):
        """Desenha o objeto, sabendo que ele está 'z' metros à frente do jogador."""
        x, y, s = projetar(self.faixa, z)
        recursos.desenhar_sprite(tela, self.imagem, x, y, self.largura * s, self.altura * s, self.cor)

    def __repr__(self):
        # Só para ajudar no print() quando estiver depurando
        return f"{self.__class__.__name__}(faixa={self.faixa}, metro={self.metro})"
