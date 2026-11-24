"""
main.py — PONTO DE PARTIDA
===========================
Para jogar, rode no terminal (dentro da pasta do projeto):

    python main.py

Este arquivo é pequeno de propósito: ele só cria o Jogo e manda rodar.
Toda a lógica está nos outros arquivos (veja o README.md).
"""

from jogo import Jogo

if __name__ == "__main__":
    Jogo().executar()
