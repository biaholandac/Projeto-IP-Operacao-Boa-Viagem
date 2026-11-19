# Operação Boa Viagem 🦈🌊

Jogo feito em **Python + Pygame** para o projeto final de Introdução à Programação.
Tema: **sustentabilidade**. Você surfa pelo mar de Boa Viagem recolhendo lixo antes que
o tempo acabe, enquanto um tubarão te persegue.

> **Equipe:** (coloquem aqui os 6 nomes)
>
> Este README já serve como base do **relatório** (a disciplina aceita o relatório no
> README). As seções marcadas com ✏️ precisam ser completadas pelo grupo no final.

![Captura provisória do jogo](docs/capturas/jogo_provisorio.png)
*(captura provisória, ainda com retângulos no lugar dos sprites)*

---

## Sumário

1. [Como instalar e rodar](#1-como-instalar-e-rodar)
2. [Como se joga](#2-como-se-joga)
3. [Quem faz o quê](#3-quem-faz-o-quê)
4. [Como o código funciona (leia com calma!)](#4-como-o-código-funciona-leia-com-calma)
5. [Regras de convivência no código](#5-regras-de-convivência-no-código)
6. [Testes](#6-testes)
7. [Guia de Git e GitHub para iniciantes](#7-guia-de-git-e-github-para-iniciantes)
8. [Cronograma sugerido](#8-cronograma-sugerido)
9. [Relatório: o que a disciplina pede](#9-relatório-o-que-a-disciplina-pede)

---

## 1. Como instalar e rodar

**Precisa ter:** Python 3.10 ou mais novo ([python.org](https://www.python.org/downloads/)).
No Windows, na instalação, marque a caixinha **"Add Python to PATH"**.

Abra o terminal **dentro da pasta do projeto** e rode:

```bash
# 1) instalar o pygame (só precisa fazer uma vez)
pip install -r requirements.txt

# 2) jogar
python main.py

# 3) rodar os testes (faça isso antes de cada commit!)
python testes/testar.py
```

> **Windows:** se `python` ou `pip` não funcionar, troque por `py` e `py -m pip`.
> **Mac/Linux:** se não funcionar, troque por `python3` e `pip3`.

No VS Code: abra a pasta do projeto (*File > Open Folder*), abra o terminal
(*Terminal > New Terminal*) e rode os comandos acima.

---

## 2. Como se joga

| Tecla | Ação |
|---|---|
| ← / → (ou A / D) | trocar de faixa |
| ↓ ou ESPAÇO (ou S) | mergulhar (passa por baixo da boia) |
| ENTER | confirmar nas telas |
| R | tentar de novo (nas telas de derrota) |
| ESC | voltar ao menu / sair |

**Objetivo:** coletar **6 latas e 6 sacos plásticos** em **2 minutos**.

| Objeto | Cor provisória | O que faz |
|---|---|---|
| Lata | vermelho | conta para a meta, +100 pontos, afasta o tubarão um pouco |
| Saco plástico | branco | conta para a meta, +100 pontos, afasta o tubarão um pouco |
| Garrafa de vidro | verde | **turbo** de velocidade por ~3 s, +50 pontos (não conta na meta) |
| Boia | laranja com listra | **obstáculo**: bater aproxima o tubarão. Mergulhe para passar por baixo |
| Piche | preto | deixa você **lento** por ~3 s (e o tubarão chega mais perto) |

**Finais possíveis:**
- ✅ **Vitória:** cumpriu a meta, o mar fica limpo e o tubarão vai comer peixes.
- 🦈 **Captura:** o tubarão te alcançou.
- ⏰ **Derrota por tempo:** o tempo (ou a pista) acabou sem a meta: "o ecossistema não foi salvo".

O tubarão aparece inteiro no começo da fase. Depois some, e só a **barbatana**
aparece (com música de tensão) quando ele chega perto.

---

## 3. Quem faz o quê

Cada arquivo tem **um dono**. O dono é quem mexe nele; se outra pessoa precisar
mudar algo ali, **combina com o dono antes**. Isso evita que duas pessoas mexam
na mesma linha (o famoso "conflito" do Git).

No começo de cada arquivo está escrito quem é o dono. Dentro do código, procure
por `TODO(Integrante N` para achar as suas tarefas (no VS Code: `Ctrl+Shift+F`).

| Quem | Papel | Arquivos | O que já funciona | Suas tarefas (TODOs) |
|---|---|---|---|---|
| **Integrante 1** | 🎨 Arte + som + design da fase *(não programa)* | `assets/`, `fase_dados.py` | o jogo roda sem nenhuma imagem | Fazer os sprites em pixel art e escolher sons/músicas livres (lista de nomes em [`assets/LEIA-ME.md`](assets/LEIA-ME.md)); posicionar itens e boias em `fase_dados.py`; ajustar dificuldade testando (junto com todos, em `config.py`) |
| **Integrante 2** | 🏄 Jogador | `jogador.py` | trocar de faixa, mergulho, turbo, lentidão | troca de faixa suave (animação); efeito visual do turbo e do piche; balançar na água; sprite de mergulho |
| **Integrante 3** | 🦈 Tubarão | `tubarao.py`, `cenas_tubarao.py` | distância, aproximar/afastar, aparição inicial, barbatana, música de tensão, cenas simples de captura e vitória | barbatana em zigue-zague e espuma; aparição mais dramática; animação da captura com sprites; tubarão comendo peixes na vitória |
| **Integrante 4** | 🥫 Coletáveis + recursos | `coletaveis.py`, `recursos.py` | 3 tipos de coletáveis, contagem, pontos, turbo; carregar imagens/sons sem quebrar | "+100" flutuando ao coletar; itens boiando; fade na troca de música; fonte pixel art |
| **Integrante 5** | 🌊 Mundo: obstáculos + fase | `obstaculos.py`, `objeto_mar.py`, `fase.py`, `perspectiva.py` | boia, piche, mergulho por baixo, montar a fase, desenhar mar/faixas/ondas | boia balançando depois de batida; brilho do piche; orla de Boa Viagem no horizonte; linha de chegada |
| **Integrante 6** | 🧩 Base: loop, telas, HUD, timer | `main.py`, `jogo.py`, `partida.py`, `telas.py`, `hud.py` | loop do jogo, troca de telas, colisões, fim de jogo, cronômetro, placar | pausa (tecla P); tremer a tela ao bater; ícones e barra do tubarão no HUD; telas mais bonitas com as imagens |
| **Todos** | 📋 | `config.py`, `testes/`, `README.md`, slides | | testar o jogo, GitHub, relatório, slides e apresentação (todos apresentam) |

> **Dica:** o Integrante 1 não programa, mas pode e deve **testar** e **ajustar números**
> (`fase_dados.py` e `config.py` são só números). É o "game designer" do grupo.

---

## 4. Como o código funciona (leia com calma!)

### 4.1 O mapa dos arquivos

```
main.py              -> só liga o jogo
└── jogo.py          -> abre a janela, roda o LOOP, troca de TELA
    ├── telas.py         -> menu, intro, tela do jogo, derrota por tempo
    ├── cenas_tubarao.py -> captura e vitória
    └── partida.py       -> UMA partida: junta tudo abaixo
        ├── jogador.py
        ├── tubarao.py
        ├── hud.py            (placar + cronômetro)
        └── fase.py           (monta a fase lendo fase_dados.py)
            ├── coletaveis.py  (Lata, SacoPlastico, GarrafaVidro)
            └── obstaculos.py  (Boia, Piche)
                 └── os dois herdam de objeto_mar.py (ObjetoDoMar)

Usados por todo mundo:
config.py       -> constantes (tamanho da tela, velocidades, tempos...)
perspectiva.py  -> converte (faixa, distância) em (x, y) na tela
recursos.py     -> carrega imagens e sons sem quebrar se faltarem
```

### 4.2 O loop do jogo

Todo jogo é um **laço infinito** que repete, ~60 vezes por segundo:

```
enquanto o jogo estiver rodando:
    1. LER EVENTOS     -> que teclas foram apertadas?
    2. ATUALIZAR (dt)  -> mexer as coisas, conferir colisões, contar o tempo
    3. DESENHAR        -> pintar tudo na tela
    4. MOSTRAR         -> pygame.display.flip()
```

Isso está em `jogo.py`, nos métodos `executar()` e `passo()`.

**O que é `dt`?** É quanto tempo passou desde o último quadro, em segundos
(mais ou menos 0,016 s). Tudo que se move usa `dt`:

```python
self.metros += self.velocidade() * dt   # velocidade em metros/segundo x segundos = metros
```

Assim o jogo roda na mesma velocidade num PC rápido ou lento.

**Por que separar `atualizar` e `desenhar`?** Para não misturar *regra* com *aparência*.
`atualizar` decide **o que acontece**; `desenhar` só **mostra** o que já foi decidido.
Isso vale para todas as classes: `Jogador`, `Tubarao`, `Partida`, as telas...

### 4.3 Estados (telas)

O jogo está sempre em **uma** tela. Elas ficam num dicionário em `jogo.py`:

```
"menu" --ENTER--> "intro" --ENTER--> "jogando" --+--> "vitoria"       --ENTER--> "menu"
                                                 +--> "captura"       --R------> "intro"
                                                 +--> "derrota_tempo" --R------> "intro"
```

Toda tela herda de `Tela` (em `telas.py`) e tem os mesmos métodos:
`ao_entrar()`, `lidar_evento(evento)`, `atualizar(dt)`, `desenhar(tela)`.
Para trocar de tela: `self.jogo.mudar_estado("nome")`.

Quando a partida acaba, `partida.resultado` vira `"vitoria"`, `"captura"` ou
`"derrota_tempo"`, e a `TelaJogo` usa essa palavra como nome da próxima tela.

### 4.4 Como funciona o "3D" (perspectiva)

Não existe 3D de verdade. Cada objeto do mar só guarda:

- `faixa`: 0, 1 ou 2 (esquerda, meio, direita)
- `metro`: em que ponto da pista ele está (fixo, vem de `fase_dados.py`)

O jogador guarda `metros` = quanto já andou. Então a distância até um objeto é:

```python
z = objeto.metro - jogador.metros     # z = 30 -> está 30 m à frente
```

A função `projetar(faixa, z)` (em `perspectiva.py`) transforma isso em
`(x, y, escala)` na tela: longe = perto do horizonte e pequeno; perto = embaixo e grande.
**Vocês não precisam entender a fórmula, só usar a função.**

Os objetos **não se movem**: quem anda é o jogador. Como `jogador.metros` aumenta,
o `z` de cada objeto diminui e ele "vem chegando" na tela.

### 4.5 Colisões

Fica em `Partida.verificar_colisoes()`. O jogador "encosta" num objeto quando:

1. estão na **mesma faixa**, e
2. a distância `z` é menor que `ALCANCE_COLISAO` (1 metro).

Aí a partida chama `objeto.ao_colidir(partida)`, **sem saber que tipo de objeto é**.
Cada classe responde do seu jeito:

| Classe | `ao_colidir` faz |
|---|---|
| `Lata`, `SacoPlastico` | some, conta +1, dá pontos, afasta o tubarão |
| `GarrafaVidro` | igual, e ainda liga o turbo do jogador |
| `Boia` | se o jogador estiver mergulhando: nada. Senão: aproxima o tubarão |
| `Piche` | deixa o jogador lento |

Isso é **polimorfismo**: o mesmo método com comportamentos diferentes.

### 4.6 Herança (POO)

```
ObjetoDoMar          (faixa, metro, ativo, desenhar, ao_colidir)
├── Coletavel        (pontos, ao_colidir = coletar)
│   ├── Lata
│   ├── SacoPlastico
│   └── GarrafaVidro (efeito = turbo)
└── Obstaculo
    ├── Boia         (ao_colidir = bater, a menos que esteja mergulhando)
    └── Piche        (ao_colidir = lentidão)

Tela
├── TelaMenu, TelaIntro, TelaJogo, TelaDerrotaTempo
└── TelaCaptura, TelaVitoria
```

As classes-filhas só escrevem **o que muda**. Ex.: `Lata` só define cor, imagem e pontos;
o resto vem de `Coletavel` e `ObjetoDoMar`.

### 4.7 O tubarão

Ele não está "no mar à frente". Guardamos só `tubarao.distancia` = quantos metros
ele está **atrás** do jogador.

- A cada quadro: `distancia += (velocidade_do_jogador - velocidade_do_tubarão) * dt`.
  O tubarão é um pouquinho mais rápido (12,2 contra 12 m/s), então se você não fizer
  nada, ele chega.
- Coletar item: `afastar(2)`. Bater na boia: `aproximar(7)`. Piche = você fica lento = ele chega.
- `distancia < 12`: barbatana + música de tensão. `distancia <= 0`: captura.

### 4.8 Imagens e sons opcionais

Todo mundo carrega arquivos **só** pelo `recursos.py`:

```python
self.imagem = recursos.carregar_imagem("lata.png")   # None se não existir
recursos.desenhar_sprite(tela, self.imagem, x, y, largura, altura, VERMELHO)
recursos.tocar_som("coleta.wav")                      # não faz nada se não existir
```

Se a imagem for `None`, `desenhar_sprite` desenha um retângulo da cor dada.
Quando o Integrante 1 coloca o arquivo em `assets/imagens/`, ele aparece sozinho.

---

## 5. Regras de convivência no código

1. **Números vão no `config.py`.** Nunca escreva `960`, `120`, `12.0` solto no código:
   use `LARGURA`, `TEMPO_LIMITE`, `VELOCIDADE_NORMAL`. Mudou um valor do `config.py`? Avise no grupo.
2. **Tela:** 960 x 600 pixels, 60 FPS. Coordenada (0, 0) é o **canto de cima à esquerda**;
   `y` cresce **para baixo**.
3. **Faixas:** `0` = esquerda, `1` = meio, `2` = direita. Distâncias em **metros**, tempos em **segundos**.
4. **Nomes em português**, sem acento no código:
   - variáveis e funções: `minusculas_com_underline` (ex.: `tempo_restante`, `ativar_turbo()`)
   - classes: `PalavrasJuntasComMaiuscula` (ex.: `SacoPlastico`)
   - constantes: `TUDO_MAIUSCULO` (ex.: `META_LATAS`)
5. **Comente em português** o *porquê* das coisas, não o óbvio.
6. **Só mexa nos seus arquivos.** Precisa de algo no arquivo do outro? Peça para o dono
   (ou combinem e um faz). Ex.: o Integrante 2 precisa que a partida chame algo novo → fala com o Integrante 6.
7. **Imagens e sons sempre via `recursos.py`.**
8. **Rode `python testes/testar.py` antes de todo commit.** Se quebrou, não suba.
9. Terminou um TODO? **Apague o comentário TODO** e escreva um comentário explicando o que fez.

---

## 6. Testes

```bash
python testes/testar.py
```

Roda o jogo **sem abrir janela** e confere 18 regras: trocar de faixa, mergulho, coletar,
turbo, piche, boia, tubarão, fim de jogo, se a fase tem itens suficientes, se não há
objetos grudados, e um **"robô" que joga a fase inteira** e precisa conseguir vencer
(se ele não vencer, a fase pode ter ficado difícil demais).

**Criou algo novo? Crie um teste.** É só uma função começando com `test_` em
`testes/testar.py`, com um `assert`:

```python
def test_turbo_acaba_depois_de_3_segundos():
    j = Jogador()
    j.ativar_turbo()
    for _ in range(int(FPS * (DURACAO_TURBO + 0.1))):
        j.atualizar(1 / FPS)
    assert not j.tem_turbo(), "o turbo deveria ter acabado"
```

---

## 7. Guia de Git e GitHub para iniciantes

**Git** guarda o histórico do código (cada "save" é um *commit*).
**GitHub** é o site onde o código fica na nuvem para o grupo todo.
A disciplina **exige** o repositório no GitHub.

### 7.1 Preparação (cada um, uma vez só)

1. Crie uma conta em [github.com](https://github.com).
2. Instale o Git: [git-scm.com](https://git-scm.com/downloads) (no Windows, aceite as opções padrão).
3. No terminal, diga quem você é:
   ```bash
   git config --global user.name "Seu Nome"
   git config --global user.email "seu-email-do-github@exemplo.com"
   ```
4. *(Opcional, mais fácil)* Instale o [GitHub Desktop](https://desktop.github.com/): faz tudo
   abaixo com botões. O VS Code também tem Git embutido (ícone de "galhos" na lateral).

### 7.2 Criar o repositório (UMA pessoa faz)

1. No GitHub: **New repository** → nome `operacao-boa-viagem` → **Public** → *Create*.
2. Coloque os arquivos deste esqueleto na pasta e rode, dentro dela:
   ```bash
   git init
   git add .
   git commit -m "Esqueleto inicial do jogo"
   git branch -M main
   git remote add origin https://github.com/USUARIO/operacao-boa-viagem.git
   git push -u origin main
   ```
3. Em **Settings > Collaborators**, adicione os outros 5 pelo nome de usuário.

### 7.3 Baixar o projeto (os outros 5, uma vez)

```bash
git clone https://github.com/USUARIO/operacao-boa-viagem.git
cd operacao-boa-viagem
pip install -r requirements.txt
python main.py
```

### 7.4 O dia a dia (o ciclo que vocês vão repetir sempre)

```bash
# 1) Antes de começar: pegue o que os outros fizeram
git checkout main
git pull

# 2) Crie um "galho" (branch) só seu para a tarefa
git checkout -b jogador-troca-suave

# 3) Programe... teste... (python main.py e python testes/testar.py)

# 4) Veja o que mudou
git status

# 5) Salve (commit) com uma mensagem clara
git add jogador.py
git commit -m "Troca de faixa suave no jogador"

# 6) Mande para o GitHub
git push -u origin jogador-troca-suave
```

7. No GitHub vai aparecer um botão **"Compare & pull request"**. Clique, escreva o que você fez
   e crie o **Pull Request (PR)**.
8. **Outra pessoa do grupo** abre o PR, testa e clica em **Merge**. Pronto, está no `main`!
9. Volte para o passo 1 para a próxima tarefa.

### 7.5 Regras de ouro

- **Nunca** programe direto no `main`. Sempre numa branch.
- **Sempre** `git pull` no `main` antes de criar uma branch nova.
- Commits **pequenos e frequentes**, com mensagem que diz o que mudou
  (✅ "Barbatana em zigue-zague"; ❌ "mudanças", "asdf").
- Só faça `git add` dos **seus** arquivos (por isso cada um tem seus arquivos!).
- **Não suba** a pasta `__pycache__` (o `.gitignore` já cuida disso).
- Antes de fazer merge, **rode o jogo e os testes**.

### 7.6 Deu conflito, e agora?

Conflito = duas pessoas mudaram a **mesma linha**. O Git marca assim no arquivo:

```
<<<<<<< HEAD
TEMPO_LIMITE = 120
=======
TEMPO_LIMITE = 90
>>>>>>> outra-branch
```

Apague as marcas, deixe o código certo (converse com a outra pessoa!), salve e:

```bash
git add config.py
git commit -m "Resolve conflito no TEMPO_LIMITE"
```

No VS Code aparecem botões "Accept Current / Accept Incoming / Accept Both" que ajudam.
**Na dúvida, chame o grupo antes de apagar o trabalho de alguém.**

### 7.7 Comandos úteis

| Comando | Para quê |
|---|---|
| `git status` | o que mudou e em qual branch eu estou |
| `git log --oneline` | histórico de commits |
| `git diff` | ver exatamente as linhas que mudaram |
| `git checkout nome-da-branch` | trocar de branch |
| `git branch` | listar as branches |
| `git restore arquivo.py` | **desfazer** mudanças não salvas num arquivo (cuidado!) |

---

## 8. Cronograma sugerido

Apresentação em **11/12**; jogo pronto em **~07/12**.

| Período | Meta |
|---|---|
| até 22/11 | todos com Git funcionando, rodando o jogo e lendo este README. Integrante 1 entrega os primeiros sprites (jogador, lata, saco, boia) |
| 23/11 a 29/11 | cada um termina os TODOs principais do seu arquivo. Integrante 1 monta a fase e escolhe as músicas |
| 30/11 a 05/12 | sprites e sons todos no jogo, ajuste de dificuldade jogando bastante, corrigir bugs |
| 06/12 a 07/12 | **jogo congelado** (só correções). Capturas de tela para o README |
| 08/12 a 10/12 | relatório no README, slides no template da disciplina, ensaio (máx. 8 min, todos falam) |

Não esqueçam de atualizar a **planilha de checkpoints** antes de cada checkpoint.

---

## 9. Relatório: o que a disciplina pede

O relatório pode ser este README. No final, completem as seções ✏️:

- **Título e membros** ✏️ (topo do arquivo)
- **Arquitetura do projeto**: já está na seção 4 (ajustem se mudarem algo)
- **Capturas de tela** ✏️: salvem em `docs/capturas/` e coloquem aqui com `![descrição](docs/capturas/arquivo.png)`
- **Ferramentas e justificativas** ✏️. Sugestão de partida:
  - *Python*: exigido pela disciplina.
  - *Pygame*: biblioteca simples para jogos 2D (janela, desenho, teclado, som), muito usada em projetos de IP.
  - *Git/GitHub*: controle de versão e trabalho em equipe (exigido).
  - *VS Code*: editor gratuito com Git embutido.
  - *(ferramenta de pixel art usada pelo Integrante 1, ex.: Piskel/Aseprite)*.
- **Divisão de trabalho**: tabela da seção 3 (atualizem com o que cada um fez de verdade) ✏️
- **Conceitos da disciplina usados e onde** (sugestão de partida):
  - *Variáveis, tipos e operadores*: todo o código; contas de velocidade e distância em `jogador.py` e `tubarao.py`.
  - *Condicionais (`if/elif/else`)*: `Partida.verificar_fim()`, `Boia.ao_colidir()`.
  - *Laços (`for`, `while`)*: loop do jogo em `jogo.py`; percorrer objetos em `Partida.verificar_colisoes()`.
  - *Funções*: `perspectiva.py`, `recursos.py`.
  - *Listas e tuplas*: posições em `fase_dados.py`; `Fase.objetos`.
  - *Dicionários*: `Partida.contagem`, `Jogo.telas`.
  - *Classes e objetos*: todos os arquivos com `class`.
  - *Herança*: `ObjetoDoMar` → `Coletavel` → `Lata`; `Tela` → `TelaMenu`...
  - *Polimorfismo*: `ao_colidir()` de cada objeto; `desenhar()` de cada tela.
  - *Módulos (`import`)*: um arquivo por responsabilidade.
- **Desafios, erros e lições** ✏️: respondam as 3 perguntas (maior erro, maior desafio, lições aprendidas).
  Dica: anotem durante o projeto, não só no final!

**Requisitos mínimos da disciplina, conferidos:**
- [x] Ambiente 2D, o usuário controla um objeto (o jogador)
- [x] Pelo menos 3 tipos de coletáveis (lata, saco, garrafa)
- [x] Contagem de cada tipo mostrada na tela (HUD)
- [x] Orientação a Objetos
- [x] Python + Pygame
