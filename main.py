"""
main.py — PONTO DE PARTIDA
===========================
Aluna: Beatriz Holanda
"""

from src.nucleo.jogo import Jogo

# Este "if" faz o jogo rodar só quando você executa ESTE arquivo
# (e não quando outro arquivo faz "import main").
if __name__ == "__main__":
    Jogo().executar()
