"""
main.py — PONTO DE PARTIDA
===========================
Dono: Bia H

Para rodar, abra o terminal dentro da pasta do projeto e digite:

    python3 main.py

Este arquivo é pequeno de propósito: ele só cria o Jogo e manda rodar.
Toda a lógica fica nos outros arquivos (veja o README.md).

Por enquanto, rodar este arquivo abre só uma JANELA AZUL VAZIA. Isso serve
para todo mundo conferir que o Python e o pygame estão funcionando.
"""

from jogo import Jogo

# Este "if" faz o jogo rodar só quando você executa ESTE arquivo
# (e não quando outro arquivo faz "import main").
if __name__ == "__main__":
    Jogo().executar()
