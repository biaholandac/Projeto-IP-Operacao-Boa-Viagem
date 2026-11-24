# Operação Boa Viagem 🦈🌊

Jogo em **Python + Pygame** para o projeto final de Introdução à Programação.
Tema: **sustentabilidade**. Você surfa pelo mar de Boa Viagem recolhendo lixo antes
que o tempo acabe, enquanto um tubarão te persegue.

> **Equipe:** Bia H, Bia N, Clara, João, Lucia e Luiza
>
> Este README também vai ser a base do **relatório** (a disciplina aceita o relatório
> no README). As seções marcadas com ✏️ são preenchidas pelo grupo no final.

**Situação atual:** este repositório tem só o **esqueleto** do jogo: os arquivos,
as classes, os nomes dos métodos e comentários explicando o que cada um deve fazer.
A lógica de cada parte vai ser escrita pela pessoa dona daquele arquivo.
Rodar o `main.py` agora abre só uma janela azul vazia: isso é esperado.

---

## Sumário

1. [A ideia do jogo](#1-a-ideia-do-jogo)
2. [Regras](#2-regras)
3. [Como instalar e rodar](#3-como-instalar-e-rodar)
4. [Arquivos e donos](#4-arquivos-e-donos)
5. [Em que ordem programar (dependências)](#5-em-que-ordem-programar-dependências)
6. [Conceitos que o código vai usar](#6-conceitos-que-o-código-vai-usar)
7. [Regras de convivência no código](#7-regras-de-convivência-no-código)
8. [Testes](#8-testes)
9. [Git e GitHub: o fluxo do grupo](#9-git-e-github-o-fluxo-do-grupo)
10. [Cronograma](#10-cronograma)
11. [Relatório: o que a disciplina pede](#11-relatório-o-que-a-disciplina-pede)

---

## 1. A ideia do jogo

O mar de Boa Viagem está cheio de lixo. O jogador surfa **para frente, sozinho**, numa
pista com **3 faixas** (visão de trás, estilo "corredor"), e precisa recolher o lixo
antes que o tempo acabe. Logo no começo aparece um **tubarão** que passa a seguir o
jogador. Depois ele some, e só a **barbatana** aparece, com música de tensão, quando
ele chega perto.

A fase **tem fim** (não é infinita) e dura cerca de **2 minutos**. Os itens ficam em
**posições fixas**, bem espaçadas ao longo da pista.

## 2. Regras

| Tecla | Ação |
|---|---|
| ← / → (ou A / D) | trocar de faixa |
| ↓ ou ESPAÇO (ou S) | mergulhar (passa por baixo da boia) |
| ENTER | confirmar nas telas |
| R | tentar de novo (nas telas de derrota) |
| ESC | voltar ao menu / sair |

Não existe pulo: a única ação além de trocar de faixa é **mergulhar**.

**Objetivo:** coletar **6 latas e 6 sacos plásticos** em **2 minutos**.

| Objeto | Tipo | O que faz |
|---|---|---|
| Lata | coletável | conta para a meta, dá pontos, afasta um pouco o tubarão |
| Saco plástico | coletável | conta para a meta, dá pontos, afasta um pouco o tubarão |
| Garrafa de vidro | coletável | **turbo** de velocidade por alguns segundos (não conta na meta) |
| Boia | obstáculo (o único) | bater nela aproxima o tubarão; mergulhando, passa por baixo |
| Piche | mancha | deixa o jogador **lento** por alguns segundos |

O placar mostra na tela a contagem de cada tipo de coletável, os pontos e o tempo.

**Finais possíveis:**
- ✅ **Vitória:** cumpriu a meta. O mar fica limpo e o tubarão vai embora comer peixes.
- 🦈 **Captura:** o tubarão encostou no jogador.
- ⏰ **Derrota por tempo:** o tempo (ou a pista) acabou sem a meta. Tela "o ecossistema
  não foi salvo" (sem tubarão).

Todos os números (tempo, metas, velocidades, distâncias) ficam em `config.py`.

---

## 3. Como instalar e rodar

**Use o Python 3.13.** O pygame ainda não instala nas versões mais novas
(como a 3.15), então não adianta pegar a última versão do site.

1. Baixe o **Python 3.13** em [python.org/downloads](https://www.python.org/downloads/)
   (procure "Python 3.13.x" na lista de versões).
   - **Windows:** na instalação, marque **"Add Python to PATH"**.
   - **Mac:** depois de instalar, abra a pasta Aplicativos > Python 3.13 e clique em
     *Install Certificates.command*.
2. Abra o terminal **dentro da pasta do projeto** e confira a versão:

```bash
python3.13 --version          # no Windows: py -3.13 --version
```

3. Instale o pygame e rode:

```bash
# instalar o pygame (só precisa fazer uma vez)
python3.13 -m pip install -r requirements.txt     # Windows: py -3.13 -m pip install -r requirements.txt

# rodar o jogo (por enquanto abre só uma janela azul)
python3.13 main.py                                # Windows: py -3.13 main.py

# rodar os testes (faça isso antes de cada commit!)
python3.13 testes/testar.py                       # Windows: py -3.13 testes/testar.py
```

**No VS Code:** abra a pasta do projeto, aperte `Cmd+Shift+P` (Mac) ou `Ctrl+Shift+P`
(Windows), digite *Python: Select Interpreter* e escolha o **Python 3.13**.

---

## 4. Arquivos e donos

Cada arquivo tem **uma dona ou um dono**. Só ela/ele mexe naquele arquivo; se outra
pessoa precisar mudar algo ali, **combina antes**. Assim duas pessoas não mexem na
mesma linha (o "conflito" do Git).

No começo de cada arquivo está escrito `Dono:`. Dentro do código, procure por
`TODO(Seu Nome)` para achar as suas tarefas (no VS Code: `Cmd+Shift+F` ou `Ctrl+Shift+F`).

| Quem | Parte | Arquivos | O que vai escrever |
|---|---|---|---|
| **João** | 🎨 Arte, som e mapa da fase *(não programa)* | `assets/`, `fase_dados.py`, `docs/capturas/` | sprites em pixel art e sons livres (nomes em [`assets/LEIA-ME.md`](assets/LEIA-ME.md)); posições dos itens em `fase_dados.py` (só números); capturas de tela; README e slides |
| **Bia H** | 🧩 Base | `main.py`, `jogo.py`, `partida.py` | loop do jogo e troca de telas; a partida: colisões, contagem, pontos e fim de jogo |
| **Bia N** | 🏄 Jogador e placar | `jogador.py`, `hud.py`, `fase.py` | controles, mergulho, turbo e lentidão; cronômetro e placar; montar a fase e desenhar o mar |
| **Luiza** | 🦈 Tubarão | `tubarao.py`, `cenas_tubarao.py` | perseguição, aparição inicial, barbatana e música de tensão; cenas de captura e de vitória |
| **Clara** | 🥫 Coletáveis e recursos | `recursos.py`, `objeto_mar.py`, `coletaveis.py` | carregar imagens, sons e fontes sem quebrar; a classe-mãe ObjetoDoMar; lata, saco e garrafa |
| **Lucia** | 🌊 Perspectiva, obstáculos e telas | `perspectiva.py`, `obstaculos.py`, `telas.py` | o "3D" (posição no mar → posição na tela); boia e piche; menu, intro e derrota por tempo |
| **Todos** | 📋 | `config.py`, `testes/`, `README.md`, slides | combinar os números, testar, relatório e apresentação |

**Mapa dos arquivos:**

```
main.py ── jogo.py ──┬── telas.py ─────────── (menu, intro, jogo, derrota por tempo)
                     ├── cenas_tubarao.py ─── (captura, vitória)
                     └── partida.py ─┬── jogador.py
                                     ├── tubarao.py
                                     ├── hud.py ────────── (placar + cronômetro)
                                     └── fase.py ──┬── fase_dados.py (posições)
                                                   ├── coletaveis.py ─┐
                                                   └── obstaculos.py ─┴── objeto_mar.py

usados por quase todos: config.py (números), recursos.py (imagens/sons), perspectiva.py (3D)
```

**Herança (POO) já montada no esqueleto:**

```
ObjetoDoMar ──┬── Coletavel ──┬── Lata
              │               ├── SacoPlastico
              │               └── GarrafaVidro
              └── Obstaculo ──┬── Boia
                              └── Piche

Tela ──┬── TelaMenu, TelaIntro, TelaJogo, TelaDerrotaTempo   (telas.py)
       └── TelaCaptura, TelaVitoria                          (cenas_tubarao.py)
```

---

## 5. Em que ordem programar (dependências)

Algumas partes precisam de outras para funcionar. Comecem pela base da pirâmide:

| Etapa | O que | Quem | Por quê |
|---|---|---|---|
| 1 | `perspectiva.py` e `recursos.py` | Lucia, Clara | quase todo mundo usa para desenhar e carregar imagens |
| 1 | `fase_dados.py` (primeiras posições) | João | a fase precisa de itens para testar |
| 2 | `objeto_mar.py`, `telas.py` (classe Tela, `texto_centralizado`, `apertou`) | Clara, Lucia | são as classes-mãe e funções que os outros herdam/usam |
| 2 | `jogo.py` (loop com `passo` e troca de telas) | Bia H | sem isso nenhuma tela aparece |
| 3 | `coletaveis.py`, `obstaculos.py` | Clara, Lucia | dependem de ObjetoDoMar |
| 3 | `jogador.py`, `hud.py` (Cronometro) | Bia N | dependem de perspectiva e recursos |
| 3 | `tubarao.py` | Luiza | depende do jogador ter `velocidade()` |
| 4 | `fase.py` | Bia N | junta fase_dados + coletáveis + obstáculos |
| 4 | `partida.py` | Bia H | junta jogador + tubarão + fase + HUD |
| 5 | telas do jogo e cenas finais | Lucia, Luiza | precisam da partida funcionando |

**Ninguém precisa ficar parado esperando:** enquanto a parte do outro não fica pronta,
dá para escrever a sua e testar sozinha com um teste em `testes/testar.py`.
Os **nomes** dos métodos já estão combinados no esqueleto: não mudem sem avisar o grupo.

---

## 6. Conceitos que o código vai usar

- **Loop do jogo** (`jogo.py`): ver eventos → atualizar → desenhar → mostrar, 60x por segundo.
  O `dt` (tempo desde o último quadro) deixa a velocidade igual em qualquer computador.
- **Estados** (`jogo.py`): o jogo está sempre em uma tela; um dicionário liga o nome
  (`"menu"`, `"jogando"`...) ao objeto da tela.
- **Perspectiva** (`perspectiva.py`): cada objeto tem `faixa` (0, 1, 2) e `z` (metros à frente);
  quanto maior o `z`, menor e mais perto do horizonte ele aparece.
- **Colisão** (`partida.py`): mesma faixa e distância muito pequena = encostou.
- **Herança e polimorfismo**: a partida chama `ao_colidir()` em qualquer objeto e cada
  classe-filha decide o que acontece.
- **Tubarão como um número**: ele guarda só a distância (em metros) atrás do jogador.
- **Imagens e sons opcionais**: se o arquivo não existir, desenha um retângulo no lugar.

---

## 7. Regras de convivência no código

1. **Números vão no `config.py`.** Nada de `960` ou `120` solto no código: use `LARGURA`,
   `TEMPO_LIMITE`... Mudou um valor do `config.py`? Avise no grupo.
2. **Tela:** 960 x 600 pixels, 60 FPS. O ponto (0, 0) é o **canto de cima à esquerda**
   e o `y` cresce **para baixo**.
3. **Faixas:** `0` = esquerda, `1` = meio, `2` = direita. Distâncias em **metros**, tempos em **segundos**.
4. **Nomes em português**, sem acento no código: `variaveis_e_funcoes`, `ClassesAssim`, `CONSTANTES`.
5. **Não mude o nome** de um método que outra pessoa usa sem combinar.
6. **Só mexa nos seus arquivos.** Precisa de algo no arquivo de outra pessoa? Peça para ela.
7. **Imagens e sons sempre pelo `recursos.py`.**
8. **Rode os testes antes de cada commit.** Se algo FALHOU, não suba.
9. Terminou um `TODO`? Apague o comentário `TODO` e explique em um comentário o que fez.

---

## 8. Testes

```bash
python3.13 testes/testar.py
```

Roda **sem abrir janela**. Cada teste aparece como:

- **OK**: passou. Hoje já passam os testes de estrutura (os arquivos importam, a herança está certa).
- **PENDENTE**: ainda não dá para testar porque o código daquela parte não foi escrito.
- **FALHOU**: algo quebrou. Leia a mensagem.

Cada pessoa tem pelo menos um teste PENDENTE com o seu nome e uma ideia de como ele
deve ficar (comentada). Quando escrever a sua parte, troque o `pendente(...)` pelo
teste de verdade. Criou algo novo? Crie um teste: é só uma função começando com `test_`
e um `assert condição, "mensagem se falhar"`.

---

## 9. Git e GitHub: o fluxo do grupo

**Git** guarda o histórico do código (cada "save" é um *commit*).
**GitHub** é o site onde o código fica na nuvem para o grupo todo.

### 9.1 Preparação (cada um, uma vez só)

1. Crie uma conta em [github.com](https://github.com) e peça para ser adicionada/o como colaborador/a do repositório.
2. Instale o Git ([git-scm.com](https://git-scm.com/downloads)). No Mac, rodar `git --version`
   no terminal já oferece instalar.
3. Diga ao Git quem você é:
   ```bash
   git config --global user.name "Seu Nome"
   git config --global user.email "seu-email-do-github@exemplo.com"
   ```
4. Baixe o projeto:
   ```bash
   git clone https://github.com/USUARIO/NOME-DO-REPOSITORIO.git
   cd NOME-DO-REPOSITORIO
   ```

### 9.2 O dia a dia (repita sempre)

```bash
git pull                    # 1) pegue o que os outros fizeram ANTES de começar
                            # 2) programe só nos SEUS arquivos e teste
python3.13 testes/testar.py # 3) confira que nada FALHOU
git status                  # 4) veja o que mudou
git add jogador.py hud.py   # 5) escolha os arquivos que vão no commit (os seus!)
git commit -m "Jogador troca de faixa"   # 6) salve com uma mensagem clara
git push                    # 7) mande para o GitHub
```

Se o `git push` reclamar que tem coisa nova no GitHub, rode `git pull` e depois `git push` de novo.

### 9.3 Regras de ouro

- **Sempre** `git pull` antes de começar.
- Commits **pequenos e frequentes**, com mensagem que diz o que mudou
  (✅ "Barbatana aparece quando o tubarão chega perto"; ❌ "mudanças").
- Faça `git add` **só dos seus arquivos**.
- **Nunca** use `git push --force`: isso pode apagar o trabalho de outra pessoa.
- A pasta `__pycache__` não vai para o GitHub (o `.gitignore` já cuida disso).

### 9.4 Deu conflito?

Conflito = duas pessoas mudaram a **mesma linha**. O Git marca assim no arquivo:

```
<<<<<<< HEAD
TEMPO_LIMITE = 120
=======
TEMPO_LIMITE = 90
>>>>>>> (versão do GitHub)
```

Converse com a outra pessoa, apague as marcas, deixe o código certo, salve e rode
`git add config.py`, `git commit -m "Resolve conflito no TEMPO_LIMITE"` e `git push`.
Na dúvida, chame o grupo antes de apagar o trabalho de alguém.

---

## 10. Cronograma

**Código pronto até 05/12**, jogo congelado em 06–07/12 e **apresentação em 11/12**.
A agenda detalhada de cada pessoa, com tarefas e datas, está na planilha
`agenda-nominal-operacao-boa-viagem.xlsx`.

---

## 11. Relatório: o que a disciplina pede

No final, completem as seções ✏️:

- **Título e membros** (topo do arquivo)
- **Arquitetura do projeto**: seção 4 (ajustem se mudarem algo)
- **Capturas de tela** ✏️: salvem em `docs/capturas/` e coloquem aqui com
  `![descrição](docs/capturas/arquivo.png)`
- **Ferramentas e justificativas** ✏️ (Python, Pygame, Git/GitHub, VS Code, ferramenta de pixel art...)
- **Divisão de trabalho** ✏️: o que cada um fez de verdade
- **Conceitos da disciplina usados e onde** ✏️: variáveis, condicionais, laços, funções,
  listas/tuplas, dicionários, classes, herança, polimorfismo, módulos. Indiquem o arquivo
  e o método onde cada um aparece.
- **Desafios, erros e lições** ✏️: maior erro, maior desafio e lições aprendidas.
  Dica: anotem durante o projeto, não só no final!

**Requisitos mínimos da disciplina** (marquem quando estiverem funcionando):
- [ ] Ambiente 2D, o usuário controla um objeto (o jogador)
- [ ] Pelo menos 3 tipos de coletáveis (lata, saco, garrafa)
- [ ] Contagem de cada tipo mostrada na tela
- [ ] Orientação a Objetos
- [ ] Python + Pygame
