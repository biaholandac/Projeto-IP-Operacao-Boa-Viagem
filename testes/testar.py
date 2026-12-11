"""
testes/testar.py — TESTES AUTOMÁTICOS

Dono: TODOS (é pra antes de cada commit!)

Como rodar (na pasta principal do projeto):

    python3 testes/testar.py

Roda SEM ABRIR JANELA (modo "headless") e confere se as coisas funcionam.
Cada teste mostra uma destas palavras:
    OK        -> passou
    PENDENTE  -> ainda não dá para testar (falta alguém escrever o código)
    FALHOU    -> algo quebrou; leia a mensagem

Por enquanto, quase tudo vai aparecer como PENDENTE: o esqueleto só tem a
estrutura. Conforme cada um programa a sua parte, troque o pendente(...) do
seu teste por asserts de verdade. No final, nenhum teste deve ficar PENDENTE.

Para criar um teste novo: escreva uma função que começa com "test_" e use
    assert <condição>, "mensagem se falhar"
"""

import os
import sys

# Modo sem janela e sem som (precisa vir ANTES de importar o pygame)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

# Deixa o Python achar a pasta principal (onde estão main.py e src/)
PASTA_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PASTA_PROJETO)

import pygame

from src.nucleo.config import *
from src.fase import fase_dados
from src.entidades.objeto_mar import ObjetoDoMar
from src.entidades.coletaveis import Coletavel, Lata, SacoPlastico, GarrafaVidro
from src.entidades.obstaculos import Obstaculo, Boia, Piche
from src.interface.telas import Tela, TelaMenu, TelaIntro, TelaJogo, TelaDerrotaTempo
from src.interface.cenas_tubarao import TelaCaptura, TelaVitoria
from src.entidades.jogador import Jogador

DT = 1 / FPS
pygame.init()
pygame.display.set_mode((LARGURA, ALTURA))


class Pendente(Exception):
    """Usada para marcar um teste que ainda não pode rodar."""


def pendente(motivo):
    raise Pendente(motivo)


def tecla(codigo):
    """Cria um evento falso de 'tecla apertada' (útil para testar o jogador)."""
    return pygame.event.Event(pygame.KEYDOWN, key=codigo)

# ESTRUTURA 

def test_todos_os_arquivos_importam():
    # Se algum arquivo tiver erro de digitação, o import lá em cima já quebra.
    import main  # noqa: F401
    from src.nucleo import jogo, partida, recursos, perspectiva  # noqa: F401
    from src.entidades import tubarao  # noqa: F401
    from src.fase import fase  # noqa: F401
    from src.interface import hud  # noqa: F401


def test_heranca_dos_objetos_do_mar():
    assert issubclass(Coletavel, ObjetoDoMar)
    assert issubclass(Obstaculo, ObjetoDoMar)
    for Classe in (Lata, SacoPlastico, GarrafaVidro):
        assert issubclass(Classe, Coletavel), f"{Classe.__name__} deveria herdar de Coletavel"
    for Classe in (Boia, Piche):
        assert issubclass(Classe, Obstaculo), f"{Classe.__name__} deveria herdar de Obstaculo"


def test_heranca_das_telas():
    for Classe in (TelaMenu, TelaIntro, TelaJogo, TelaDerrotaTempo, TelaCaptura, TelaVitoria):
        assert issubclass(Classe, Tela), f"{Classe.__name__} deveria herdar de Tela"


def test_tres_tipos_de_coletaveis_com_nomes_diferentes():
    tipos = {Lata.tipo, SacoPlastico.tipo, GarrafaVidro.tipo}
    assert tipos == {"lata", "saco", "garrafa"}, tipos


def test_config_valores_que_fazem_sentido():
    assert NUM_FAIXAS == 3
    assert TEMPO_LIMITE > 0 and META_LATAS > 0 and META_SACOS > 0
    assert HORIZONTE_Y < JOGADOR_Y < ALTURA, "o horizonte fica acima do jogador"


# FASE (para João conferir o mapa)

def todas_as_posicoes():
    return (fase_dados.LATAS + fase_dados.SACOS + fase_dados.GARRAFAS +
            fase_dados.BOIAS + fase_dados.PICHES)


def test_fase_posicoes_validas():
    for faixa, metro in todas_as_posicoes():
        assert faixa in (0, 1, 2), f"Faixa {faixa} não existe (use 0, 1 ou 2)"
        assert 0 < metro < fase_dados.COMPRIMENTO, f"Metro {metro} fora da pista"


def test_fase_objetos_nao_grudados():
    """Dois objetos na MESMA faixa precisam de pelo menos 30 m entre eles."""
    todas = sorted(todas_as_posicoes())
    for (f1, m1), (f2, m2) in zip(todas, todas[1:]):
        if f1 == f2:
            assert m2 - m1 >= 30, f"Objetos muito perto na faixa {f1}: metros {m1} e {m2}"


def test_fase_tem_itens_suficientes():
    if not fase_dados.LATAS and not fase_dados.SACOS:
        pendente("o João ainda não preencheu fase_dados.py")
    assert len(fase_dados.LATAS) >= META_LATAS, "Menos latas na fase do que a meta!"
    assert len(fase_dados.SACOS) >= META_SACOS, "Menos sacos na fase do que a meta!"


# Cada dono troca o pendente(...) pelo teste de verdade. O comentário
# mostra uma ideia de como ficaria.

def test_jogador_troca_de_faixa_sem_sair_da_pista():
    j = Jogador()
    for _ in range(3):
        j.lidar_evento(tecla(pygame.K_LEFT))
    assert j.faixa == FAIXA_ESQUERDA, "Não pode passar da faixa da esquerda"
    for _ in range(3):
        j.lidar_evento(tecla(pygame.K_RIGHT))
    assert j.faixa == FAIXA_DIREITA, "Não pode passar da faixa da direita"


def test_jogador_anda_para_frente():
    j = Jogador()
    for _ in range(FPS):      # 1 segundo de jogo
        j.atualizar(DT)
    assert abs(j.metros - VELOCIDADE_NORMAL) < 0.5


def test_cronometro_texto():
    from src.interface.hud import Cronometro
    c = Cronometro(120)
    assert c.texto() == "2:00"
    c.atualizar(30)
    assert c.texto() == "1:30"


def test_perspectiva_jogador_na_altura_certa():
    # Quando um objeto está na faixa do meio e bem na linha do jogador (z = 0), a sua função projetar precisa devolver o centro horizontal, a altura do jogador e escala 1.0
    from src.nucleo.perspectiva import projetar
    x, y, s = projetar(FAIXA_MEIO, 0)
    assert (x, y, s) == (CENTRO_X, JOGADOR_Y, 1.0)


def test_tubarao_aproxima_e_afasta():
    from src.entidades.tubarao import Tubarao
    t = Tubarao()
    antes = t.distancia
    t.aproximar(5)
    assert t.distancia == antes - 5, "aproximar(5) deveria diminuir a distância em 5"
    t.afastar(5)
    assert t.distancia == antes, "afastar(5) deveria voltar a distância ao valor de antes"
    t.aproximar(1000)
    assert t.distancia == 0, "A distância não pode ficar negativa"
    t.afastar(1000)
    assert t.distancia == TUBARAO_DISTANCIA_MAXIMA, "A distância não pode passar do máximo"


def test_coletar_lata_conta_na_partida():
    pendente("Clara + Bia H: escrever Coletavel.ao_colidir e Partida.registrar_coleta")
    # from partida import Partida
    # p = Partida()
    # Lata(FAIXA_MEIO, 10).ao_colidir(p)
    # assert p.contagem["lata"] == 1


def test_mergulhar_passa_por_baixo_da_boia():
    from src.nucleo.partida import Partida
    p = Partida()
    p.jogador.mergulhar()
    Boia(FAIXA_MEIO, 10).ao_colidir(p)
    assert p.batidas_em_boia == 0, "Mergulhando, não pode bater na boia"


def test_meta_cumprida_vence():
    from src.nucleo.partida import Partida
    p = Partida()
    p.contagem["lata"] = META_LATAS
    p.contagem["saco"] = META_SACOS
    p.atualizar(DT)
    assert p.resultado == "vitoria"


# ----------------------------------------------------------------------
def rodar_todos():
    testes = [(nome, f) for nome, f in globals().items() if nome.startswith("test_")]
    falhas = 0
    pendentes = 0
    for nome, funcao in testes:
        try:
            funcao()
            print(f"OK        {nome}")
        except Pendente as motivo:
            pendentes += 1
            print(f"PENDENTE  {nome} ({motivo})")
        except Exception as erro:  # mostra o erro e continua para os próximos testes
            falhas += 1
            print(f"FALHOU    {nome}: {type(erro).__name__}: {erro}")
    print()
    passaram = len(testes) - falhas - pendentes
    print(f"{passaram} OK, {pendentes} pendentes, {falhas} falharam (de {len(testes)}).")
    if falhas:
        sys.exit(1)


if __name__ == "__main__":
    rodar_todos()

def test_balanco_fica_entre_menos_1_e_1():
    j = Jogador()
    for metros in range(0, 100):
        j.metros = metros
        assert -1.0 <= j._balanco() <= 1.0

def test_hud_desenha_sem_erro_mesmo_sem_icones():
    p = Partida()
    tela = pygame.Surface((LARGURA, ALTURA))
    p.hud.desenhar(tela, p)              
    p.hud.icone_lata = None
    p.hud.icone_saco = None
    p.hud.desenhar(tela, p)

def test_linha_de_chegada_desenha_sem_erro():
    tela = pygame.Surface((LARGURA, ALTURA))
    fase = Fase()
    for metros in (0, fase.comprimento - 60, fase.comprimento - 1, fase.comprimento):
        fase.desenhar_mar(tela, metros)   

def test_hud_barra_do_tubarao_aguenta_distancias_extremas():
    p = Partida()
    tela = pygame.Surface((LARGURA, ALTURA))
    for distancia in (0.0, TUBARAO_DISTANCIA_PERIGO, TUBARAO_DISTANCIA_MAXIMA):
        p.tubarao.distancia = distancia
        p.hud.desenhar(tela, p)           