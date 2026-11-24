"""
testes/testar.py — TESTES AUTOMÁTICOS
=======================================
Dono: TODOS (rode antes de cada commit!)

Como rodar (na pasta principal do projeto):

    python testes/testar.py

Roda o jogo SEM ABRIR JANELA (modo "headless") e confere se as regras
funcionam. Se tudo der certo, aparece "TODOS OS TESTES PASSARAM".
Se algo quebrar, aparece qual teste falhou e por quê.

Também funciona com pytest, se alguém quiser:  python -m pytest testes/

Para criar um teste novo: escreva uma função que começa com "test_" e use
assert <condição>, "mensagem se falhar".
"""

import os
import sys

# Modo sem janela e sem som (precisa vir ANTES de importar o pygame)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

# Deixa o Python achar os arquivos da pasta principal (config.py, jogo.py...)
PASTA_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PASTA_PROJETO)

import pygame

from config import *
import fase_dados
from jogo import Jogo
from partida import Partida
from jogador import Jogador
from tubarao import Tubarao
from coletaveis import Lata, SacoPlastico, GarrafaVidro
from obstaculos import Boia, Piche

DT = 1 / FPS
pygame.init()
pygame.display.set_mode((LARGURA, ALTURA))


def tecla(codigo):
    """Cria um evento falso de 'tecla apertada'."""
    return pygame.event.Event(pygame.KEYDOWN, key=codigo)


def partida_vazia():
    """Partida sem nenhum objeto no mar (para testar um objeto de cada vez)."""
    p = Partida()
    p.fase.objetos = []
    return p


def andar_ate(partida, metro):
    """Avança a partida quadro a quadro até o jogador chegar no metro dado."""
    while partida.jogador.metros < metro and partida.resultado is None:
        partida.atualizar(DT)


# ----------------------------------------------------------------------
# FASE (útil para o Integrante 1 conferir o mapa)
# ----------------------------------------------------------------------
def test_fase_tem_itens_suficientes():
    assert len(fase_dados.LATAS) >= META_LATAS, "Menos latas na fase do que a meta!"
    assert len(fase_dados.SACOS) >= META_SACOS, "Menos sacos na fase do que a meta!"


def test_fase_posicoes_validas():
    todas = (fase_dados.LATAS + fase_dados.SACOS + fase_dados.GARRAFAS +
             fase_dados.BOIAS + fase_dados.PICHES)
    for faixa, metro in todas:
        assert faixa in (0, 1, 2), f"Faixa {faixa} não existe (use 0, 1 ou 2)"
        assert 0 < metro < fase_dados.COMPRIMENTO, f"Metro {metro} fora da pista"


def test_fase_objetos_nao_grudados():
    """Dois objetos na MESMA faixa precisam de pelo menos 30 m entre eles."""
    todas = sorted(fase_dados.LATAS + fase_dados.SACOS + fase_dados.GARRAFAS +
                   fase_dados.BOIAS + fase_dados.PICHES, key=lambda p: (p[0], p[1]))
    for (f1, m1), (f2, m2) in zip(todas, todas[1:]):
        if f1 == f2:
            assert m2 - m1 >= 30, f"Objetos muito perto na faixa {f1}: metros {m1} e {m2}"


# ----------------------------------------------------------------------
# JOGADOR
# ----------------------------------------------------------------------
def test_jogador_troca_de_faixa_sem_sair_da_pista():
    j = Jogador()
    assert j.faixa == FAIXA_MEIO
    j.lidar_evento(tecla(pygame.K_LEFT))
    j.lidar_evento(tecla(pygame.K_LEFT))
    j.lidar_evento(tecla(pygame.K_LEFT))
    assert j.faixa == FAIXA_ESQUERDA, "Não pode passar da faixa da esquerda"
    for _ in range(5):
        j.lidar_evento(tecla(pygame.K_RIGHT))
    assert j.faixa == FAIXA_DIREITA, "Não pode passar da faixa da direita"


def test_jogador_mergulho_acaba_sozinho():
    j = Jogador()
    j.lidar_evento(tecla(pygame.K_SPACE))
    assert j.mergulhando
    for _ in range(int(FPS * (DURACAO_MERGULHO + 0.1))):
        j.atualizar(DT)
    assert not j.mergulhando, "O mergulho deveria acabar sozinho"


def test_jogador_anda_para_frente():
    j = Jogador()
    for _ in range(FPS):  # 1 segundo
        j.atualizar(DT)
    assert abs(j.metros - VELOCIDADE_NORMAL) < 0.5


# ----------------------------------------------------------------------
# COLETÁVEIS E OBSTÁCULOS
# ----------------------------------------------------------------------
def test_coletar_lata_e_saco_conta_e_afasta_tubarao():
    p = partida_vazia()
    p.fase.objetos = [Lata(FAIXA_MEIO, 20), SacoPlastico(FAIXA_MEIO, 40)]
    distancia_antes = p.tubarao.distancia
    andar_ate(p, 45)
    assert p.contagem["lata"] == 1 and p.contagem["saco"] == 1
    assert p.pontos == PONTOS_LATA + PONTOS_SACO
    # andou 45 m: o tubarão ganha um pouco pela velocidade, mas perde 2x por coletar
    esperado = distancia_antes - (TUBARAO_VELOCIDADE - VELOCIDADE_NORMAL) * 45 / VELOCIDADE_NORMAL \
        + 2 * TUBARAO_AFASTA_COLETA
    assert abs(p.tubarao.distancia - esperado) < 0.3


def test_item_em_outra_faixa_nao_e_coletado():
    p = partida_vazia()
    p.fase.objetos = [Lata(FAIXA_ESQUERDA, 20)]
    andar_ate(p, 30)
    assert p.contagem["lata"] == 0


def test_garrafa_da_turbo():
    p = partida_vazia()
    p.fase.objetos = [GarrafaVidro(FAIXA_MEIO, 10)]
    andar_ate(p, 12)
    assert p.contagem["garrafa"] == 1
    assert p.jogador.tem_turbo()
    assert p.jogador.velocidade() > VELOCIDADE_NORMAL


def test_piche_deixa_lento():
    p = partida_vazia()
    p.fase.objetos = [Piche(FAIXA_MEIO, 10)]
    andar_ate(p, 12)
    assert p.jogador.tem_lentidao()
    assert p.jogador.velocidade() < VELOCIDADE_NORMAL


def test_bater_na_boia_aproxima_tubarao():
    p = partida_vazia()
    p.fase.objetos = [Boia(FAIXA_MEIO, 10)]
    andar_ate(p, 15)
    assert p.batidas_em_boia == 1
    assert p.tubarao.distancia < TUBARAO_DISTANCIA_INICIAL - TUBARAO_APROXIMA_BOIA + 0.5


def test_mergulhar_passa_por_baixo_da_boia():
    p = partida_vazia()
    p.fase.objetos = [Boia(FAIXA_MEIO, 10)]
    andar_ate(p, 6)               # chega perto da boia
    p.lidar_evento(tecla(pygame.K_SPACE))  # mergulha
    andar_ate(p, 15)
    assert p.batidas_em_boia == 0, "Mergulhando, não deveria bater na boia"


# ----------------------------------------------------------------------
# FIM DE JOGO
# ----------------------------------------------------------------------
def test_tubarao_pega_jogador():
    p = partida_vazia()
    p.tubarao.distancia = 0.5
    p.tubarao.aproximar(1)
    p.atualizar(DT)
    assert p.resultado == "captura"


def test_tempo_acaba_e_ecossistema_nao_salvo():
    p = partida_vazia()
    p.tubarao.distancia = TUBARAO_DISTANCIA_MAXIMA
    p.cronometro.restante = 0.01
    p.atualizar(DT)
    assert p.resultado == "derrota_tempo"


def test_meta_cumprida_vence():
    p = partida_vazia()
    p.contagem["lata"] = META_LATAS
    p.contagem["saco"] = META_SACOS
    p.atualizar(DT)
    assert p.resultado == "vitoria"


def test_cronometro_texto():
    p = Partida()
    assert p.cronometro.texto() == "2:00"
    p.cronometro.restante = 65.2
    assert p.cronometro.texto() == "1:06"


# ----------------------------------------------------------------------
# JOGO COMPLETO, SEM JANELA
# ----------------------------------------------------------------------
def jogar_sozinho(jogo):
    """Um 'robô' simples que joga: vai até o próximo item e mergulha nas boias."""
    p = jogo.partida
    j = p.jogador
    proximos = sorted((o for o in p.fase.objetos if o.ativo and o.metro > j.metros),
                      key=lambda o: o.metro)
    eventos = []
    # Mergulha se tiver uma boia logo à frente na mesma faixa
    for o in proximos:
        if isinstance(o, Boia) and o.faixa == j.faixa and o.metro - j.metros < 4:
            eventos.append(tecla(pygame.K_SPACE))
            break
    # Vai para a faixa do próximo coletável (lata ou saco)
    for o in proximos:
        if isinstance(o, (Lata, SacoPlastico)):
            if o.faixa < j.faixa:
                eventos.append(tecla(pygame.K_LEFT))
            elif o.faixa > j.faixa:
                eventos.append(tecla(pygame.K_RIGHT))
            break
    return eventos


def test_jogo_inteiro_passa_por_todas_as_telas():
    jogo = Jogo()
    assert jogo.estado == "menu"
    jogo.passo(DT, [tecla(pygame.K_RETURN)])
    assert jogo.estado == "intro"
    jogo.passo(DT, [tecla(pygame.K_RETURN)])
    assert jogo.estado == "jogando"

    # Sem apertar nada: deve terminar em captura ou derrota por tempo
    for _ in range(FPS * (TEMPO_LIMITE + 5)):
        jogo.passo(DT, [])
        if jogo.estado != "jogando":
            break
    assert jogo.estado in ("captura", "derrota_tempo"), jogo.estado
    for _ in range(FPS * 2):       # deixa a cena final rodar 2 s
        jogo.passo(DT, [])
    jogo.passo(DT, [tecla(pygame.K_RETURN)])
    assert jogo.estado == "menu"


def test_fase_pode_ser_vencida():
    """O robô joga a fase. Se ele não conseguir vencer, a fase pode estar difícil demais."""
    jogo = Jogo()
    jogo.mudar_estado("intro")
    jogo.passo(DT, [tecla(pygame.K_RETURN)])
    for _ in range(FPS * (TEMPO_LIMITE + 5)):
        jogo.passo(DT, jogar_sozinho(jogo))
        if jogo.estado != "jogando":
            break
    assert jogo.estado == "vitoria", (
        f"O robô não venceu ({jogo.estado}). Contagem: {jogo.partida.contagem}, "
        f"tubarão a {jogo.partida.tubarao.distancia:.1f} m")
    for _ in range(FPS * 2):
        jogo.passo(DT, [])
    print(f"   (robô venceu com {jogo.partida.pontos} pontos, "
          f"sobrando {jogo.partida.cronometro.texto()})")


# ----------------------------------------------------------------------
def rodar_todos():
    testes = [(nome, f) for nome, f in globals().items() if nome.startswith("test_")]
    falhas = 0
    for nome, funcao in testes:
        try:
            funcao()
            print(f"OK     {nome}")
        except Exception as erro:  # mostra o erro e continua para os próximos testes
            falhas += 1
            print(f"FALHOU {nome}: {type(erro).__name__}: {erro}")
    print()
    if falhas:
        print(f"{falhas} de {len(testes)} testes FALHARAM.")
        sys.exit(1)
    print(f"TODOS OS TESTES PASSARAM ({len(testes)}).")


if __name__ == "__main__":
    rodar_todos()
