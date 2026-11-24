"""
objeto_mar.py — CLASSE-MÃE DE TUDO QUE FICA PARADO NO MAR
===========================================================
Dono: Clara

Latas, sacos, garrafas, boias e piche têm muita coisa em comum:
    - uma faixa (0, 1, 2) e uma posição fixa na pista (em metros)
    - um jeito de se desenhar com perspectiva
    - algo que acontece quando o jogador encosta neles

Então criamos UMA classe-mãe (ObjetoDoMar) com o que é comum, e as classes-filhas
(Coletavel, Obstaculo, Lata, Boia...) HERDAM dela e só mudam o que é diferente.
Isso é HERANÇA (POO).

Cada filha reescreve o método ao_colidir(partida) do seu jeito: a partida chama
o MESMO método em qualquer objeto, sem saber se é lata ou boia. Isso é
POLIMORFISMO (POO).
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
        self.imagem = None
        # TODO(Clara): se a classe tiver nome_imagem, carregar com recursos.carregar_imagem.

    def ao_colidir(self, partida):
        """O que acontece quando o jogador encosta. Na mãe: nada.
        As filhas reescrevem este método."""
        pass

    def desenhar(self, tela, z):
        """Desenha o objeto, sabendo que ele está 'z' metros à frente do jogador.
        Dica: x, y, s = projetar(self.faixa, z) e depois recursos.desenhar_sprite(...)
        com largura * s e altura * s."""
        # TODO(Clara)
        pass

    def __repr__(self):
        # Só para ajudar no print() quando estiver procurando um erro
        return f"{self.__class__.__name__}(faixa={self.faixa}, metro={self.metro})"
