
# Operação Boa Viagem 🦈🌊

Jogo desenvolvido em **Python e Pygame** como projeto final da disciplina de Introdução à Programação.

O jogador surfa pelo mar de Boa Viagem, recolhendo resíduos que estão espalhados pela pista enquanto tenta escapar de um tubarão. Durante a partida, é necessário desviar de obstáculos, utilizar mergulhos e aproveitar os itens encontrados para alcançar a meta antes que o tempo termine.

**Equipe:** Beatriz Novo, Beatriz Holanda, Clara Galamba, João Marcelo Casado, Luiza Severo e Maria Lúcia Fragoso.

---

## 🎮 Como funciona o jogo

A partida acontece em uma pista com **três faixas**, pelas quais o jogador pode se movimentar. O jogo possui duração de **40 segundos**, e o objetivo principal é recolher:

- 3 latas;
- 3 sacos plásticos.

Enquanto coleta os itens, o jogador precisa evitar obstáculos e controlar a distância em relação ao tubarão.

### Controles

| Tecla | Ação |
|---|---|
| ← / → ou A / D | Trocar de faixa |
| ↓, Espaço ou S | Mergulhar |
| Enter | Confirmar nas telas |
| R | Tentar novamente após a derrota |
| Esc | Voltar ao menu ou sair |

### Coletáveis

Os coletáveis são objetos espalhados pela pista que podem ser recolhidos pelo jogador. Cada tipo possui uma função diferente.

| Coletável | Efeito |
|---|---|
| Lata | Conta para a meta de coleta, concede pontos e afasta o tubarão |
| Saco plástico | Conta para a meta de coleta, concede pontos e afasta o tubarão |
| Garrafa de vidro | Ativa um turbo por alguns segundos, aumentando a velocidade do jogador |

### Obstáculos

Além dos coletáveis, existem objetos que atrapalham o progresso do jogador.

| Obstáculo | Efeito |
|---|---|
| Boia | Aproxima o tubarão. O jogador pode passar por baixo dela utilizando o mergulho |
| Piche | Deixa o jogador mais lento por alguns segundos |

### Condições de término

A partida pode terminar de três maneiras:

- **Vitória:** o jogador consegue cumprir a meta de coleta.
- **Captura:** o tubarão alcança o jogador.
- **Derrota por tempo:** o tempo da partida acaba antes de cumprir o objetivo.

---

## 🛠️ Tecnologias, bibliotecas e ferramentas utilizadas

Para o desenvolvimento do projeto, foram utilizadas ferramentas de programação, versionamento e comunicação, que permitiram organizar o trabalho e integrar as diferentes partes do jogo.

### Python

Linguagem utilizada para desenvolver toda a lógica do jogo. Permitiu implementar os personagens, objetos, movimentação, colisões, regras da partida e organização do código por meio de funções e classes.

### Pygame

Biblioteca principal utilizada para o desenvolvimento do jogo 2D. Foi utilizada para:

- Criar e controlar a janela do jogo.
- Capturar eventos do teclado.
- Desenhar os elementos e cenários na tela.
- Controlar a atualização dos frames.
- Reproduzir músicas e efeitos sonoros.
- Gerenciar o tempo de execução e as atualizações da partida.

### Bibliotecas nativas do Python

Além do Pygame, foram utilizados módulos nativos:

- **random:** utilizado para gerar valores aleatórios, como parte da lógica de posicionamento dos elementos.
- **os:** utilizado no gerenciamento dos caminhos e arquivos de recursos.
- **sys:** utilizado nos testes para configurar os caminhos de importação.

### Ferramentas de desenvolvimento e colaboração

- **Visual Studio Code (VS Code):** ambiente utilizado para escrever, editar e executar os códigos Python.
- **Git e GitHub:** utilizados para versionar o projeto, compartilhar alterações e integrar os arquivos desenvolvidos pelos integrantes.
- **WhatsApp:** utilizado para comunicação entre os integrantes, esclarecimento de dúvidas e organização das atividades.
- **Microsoft Excel:** utilizado para organizar e acompanhar a divisão das tarefas e responsabilidades do grupo.

---

## 📂 Arquitetura e organização do projeto

O projeto foi organizado de forma modular, dividindo as responsabilidades entre diferentes arquivos. Essa organização facilitou o desenvolvimento em equipe e permitiu que cada integrante trabalhasse em uma parte específica do jogo.

### Estrutura de diretórios

```text
Projeto-IP-Operacao-Boa-Viagem/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── teste_partida.py
│
├── assets/
│   ├── fontes/
│   ├── imagens/
│   └── sons/
│
├── docs/
│   ├── capturas/
│   ├── Operacao-Boa-Viagem-brand-guide-v2.pdf
│   ├── mapa_projeto_operacao_boa_viagem.pdf
│   ├── variaveis-do-programa.pdf
│   └── agenda-nominal-operacao-boa-viagem.xlsx
│
├── testes/
│   └── testar.py
│
└── src/
    ├── nucleo/
    │   ├── config.py
    │   ├── jogo.py
    │   ├── partida.py
    │   ├── recursos.py
    │   └── perspectiva.py
    │
    ├── entidades/
    │   ├── jogador.py
    │   ├── tubarao.py
    │   ├── objeto_mar.py
    │   ├── coletaveis.py
    │   └── obstaculos.py
    │
    ├── fase/
    │   ├── fase.py
    │   └── fase_dados.py
    │
    └── interface/
        ├── hud.py
        ├── telas.py
        └── cenas_tubarao.py
```

O código fica todo em `src/`, dividido em quatro pacotes (cada pasta tem um `__init__.py`):

| Pasta | O que reúne |
|---|---|
| `src/nucleo/` | Configurações, loop principal, partida, carregamento de recursos e cálculo da perspectiva. |
| `src/entidades/` | Jogador, tubarão e os objetos do mar (coletáveis e obstáculos). |
| `src/fase/` | Montagem da fase e as posições fixas dos itens. |
| `src/interface/` | HUD, telas e cenas de captura e vitória. |

Os imports partem da raiz do projeto, por exemplo `from src.nucleo.config import *`. Por isso o jogo e os testes devem ser rodados da pasta principal.

### Responsabilidade dos principais arquivos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Ponto de entrada do jogo, responsável por iniciar sua execução. |
| `jogo.py` | Inicializa a janela, controla o loop principal e gerencia a troca de telas. |
| `partida.py` | Integra jogador, tubarão, HUD e fase, além de verificar colisões e condições de término. |
| `telas.py` | Implementa o menu, a introdução, a tela de jogo e a derrota por tempo. |
| `hud.py` | Exibe as informações da partida, como pontuação, cronômetro e quantidade de itens coletados. |
| `jogador.py` | Controla a movimentação, o mergulho e os efeitos recebidos pelo personagem. |
| `fase_dados.py` | Armazena as posições dos objetos distribuídos pelo percurso. |
| `fase.py` | Monta a fase, instancia os objetos e organiza a representação do percurso. |
| `tubarao.py` | Controla o comportamento, a aproximação e a captura do jogador pelo tubarão. |
| `cenas_tubarao.py` | Implementa as cenas de captura e vitória. |
| `recursos.py` | Centraliza o carregamento de imagens, sons e fontes, além de funções de desenho. |
| `objeto_mar.py` | Define a classe-base `ObjetoDoMar`, reunindo características comuns dos objetos presentes na pista. |
| `coletaveis.py` | Implementa os coletáveis: lata, saco plástico e garrafa de vidro. |
| `perspectiva.py` | Calcula a projeção dos objetos na tela de acordo com sua posição e distância. |
| `obstaculos.py` | Implementa os obstáculos boia e piche. |
| `config.py` | Centraliza as constantes e configurações gerais do jogo. |

### Relação entre os arquivos

Os módulos trabalham em conjunto para garantir o funcionamento do jogo:

- `main.py` inicia a execução por meio de `jogo.py`.
- `jogo.py` controla o funcionamento geral e a navegação entre as telas.
- `partida.py` reúne os principais elementos necessários para executar uma partida.
- `jogador.py` e `tubarao.py` controlam os personagens.
- `hud.py` apresenta as informações da partida.
- `fase.py` organiza os objetos utilizando os dados de `fase_dados.py`.
- `coletaveis.py` e `obstaculos.py` implementam os objetos presentes no percurso.
- `objeto_mar.py` fornece uma estrutura comum para os coletáveis e obstáculos.
- `perspectiva.py` calcula a posição dos elementos na tela.
- `recursos.py` centraliza o carregamento e a utilização dos recursos visuais e sonoros.
- `telas.py` e `cenas_tubarao.py` organizam as diferentes telas e cenas do jogo.
- `config.py` fornece valores e configurações utilizados pelos diferentes módulos.

---

## 🧠 Conceitos da disciplina utilizados no projeto

Durante o desenvolvimento, foram aplicados conceitos de Introdução à Programação e Programação Orientada a Objetos (POO).

| Conceito | Aplicação no projeto |
|---|---|
| Classes e objetos | Utilizados para representar os elementos do jogo, como `Jogador`, `Tubarao`, `Fase` e os diferentes objetos do mar. |
| Herança | Aplicada na classe `ObjetoDoMar`, que serve como base para `Coletavel` e `Obstaculo`. Essas classes, por sua vez, possuem subclasses específicas. |
| Polimorfismo | Utilizado quando diferentes subclasses implementam seus próprios comportamentos para métodos como `ao_colidir()` e `desenhar()`. |
| Condicionais (`if`, `elif`, `else`) | Utilizadas para verificar colisões, controlar estados, identificar eventos e determinar as condições de vitória e derrota. |
| Laço `while` | Utilizado no loop principal do jogo, mantendo a execução enquanto a partida estiver ativa. |
| Laço `for` | Utilizado para percorrer coleções de objetos e processar eventos e elementos do jogo. |
| Listas | Utilizadas para armazenar e percorrer os objetos distribuídos pela fase e outras coleções de elementos. |
| Tuplas | Utilizadas para agrupar informações que não precisam ser modificadas, como posições dos objetos e coordenadas. |
| Dicionários | Utilizados para relacionar informações por meio de chaves e valores, como a organização das telas e a contagem dos itens coletados. |
| Funções e métodos (`def`) | Utilizados para modularizar o código, separar responsabilidades e evitar a repetição de instruções. |
| Módulos e importações | Utilizados para dividir o projeto em arquivos independentes que compartilham funcionalidades e informações. |

### Aplicação da Programação Orientada a Objetos

Um dos principais exemplos de POO no projeto está na organização dos objetos presentes no mar.

A classe `ObjetoDoMar` reúne características comuns, como faixa, posição e métodos relacionados ao desenho e à interação com a partida.

A partir dela, são organizadas outras classes:

```text
ObjetoDoMar
│
├── Coletavel
│   ├── Lata
│   ├── SacoPlastico
│   └── GarrafaVidro
│
└── Obstaculo
    ├── Boia
    └── Piche
```

Essa estrutura permite reutilizar características comuns e implementar comportamentos específicos para cada tipo de objeto.

---

## 📅 Divisão de trabalho

O projeto foi desenvolvido por seis integrantes, com responsabilidades divididas de acordo com os diferentes sistemas do jogo.

### João Marcelo — Recursos visuais e sonoros

**Arquivos:** `assets/`

Responsável pela parte visual e sonora do projeto.

Principais responsabilidades:

- Organizar as imagens e os sprites utilizados no jogo.
- Disponibilizar os efeitos sonoros e as músicas.
- Desenvolver e organizar os recursos visuais utilizados nos cenários.
- Preparar os elementos gráficos necessários para a identidade visual do jogo.

### Beatriz Holanda — Inicialização e controle geral do jogo

**Arquivos:** `main.py`, `jogo.py`, `partida.py`, `telas.py`

Responsável pela estrutura principal do jogo e pela integração dos diferentes sistemas.

Principais responsabilidades:

- Inicializar o Pygame e preparar a janela do jogo.
- Controlar o loop principal, responsável pela atualização e exibição contínua do jogo.
- Gerenciar a troca entre as diferentes telas.
- Controlar o início, a execução e o encerramento das partidas.
- Integrar os sistemas de jogador, tubarão, HUD, fase e demais elementos.
- Coordenar a lógica geral de funcionamento da partida.

### Beatriz Novo — Jogador, HUD e fase

**Arquivos:** `jogador.py`, `hud.py`, `fase.py`, `fase_dados.py`

Responsável pelo personagem controlado pelo jogador, pelas informações exibidas na tela e pela organização dos dados e elementos da fase.

Principais responsabilidades:

- Implementar a movimentação do jogador entre as três faixas.
- Controlar o mergulho e os estados de movimento do personagem.
- Gerenciar as interações do jogador com os objetos da pista.
- Desenvolver o HUD, exibindo informações como pontuação, tempo e quantidade de itens coletados.
- Definir os dados e as posições dos objetos distribuídos pela fase.
- Controlar a montagem e a organização da fase.

### Clara — Recursos e objetos do mar

**Arquivos:** `recursos.py`, `objeto_mar.py`, `coletaveis.py`

Responsável pelo carregamento e gerenciamento dos recursos utilizados no jogo, além da estrutura dos objetos presentes no mar.

Principais responsabilidades:

- Implementar o carregamento de imagens, sons e fontes.
- Gerenciar a reprodução de efeitos sonoros e músicas.
- Criar mecanismos de armazenamento em cache para evitar carregamentos repetidos.
- Garantir que o jogo continue funcionando mesmo quando algum recurso não estiver disponível.
- Desenvolver a classe-base `ObjetoDoMar`, que reúne características comuns dos objetos presentes na pista.
- Implementar os coletáveis por meio de classes que herdam da estrutura-base.

Os principais coletáveis desenvolvidos são:

- `Lata`: representa as latas recolhidas pelo jogador.
- `SacoPlastico`: representa os sacos plásticos que devem ser coletados.
- `GarrafaVidro`: representa as garrafas que concedem o efeito de turbo.

### Lucia — Perspectiva e obstáculos

**Arquivos:** `perspectiva.py`, `obstaculos.py`

Responsável pelo funcionamento da perspectiva da pista e pelos obstáculos presentes no percurso.

Principais responsabilidades:

- Implementar o sistema de perspectiva, transformando a posição dos objetos na pista em coordenadas na tela.
- Controlar o posicionamento e o tamanho dos objetos de acordo com a distância em relação ao jogador.
- Desenvolver os obstáculos presentes no percurso.
- Implementar a boia e o piche, incluindo seus efeitos durante a partida.
- Utilizar a estrutura-base `ObjetoDoMar` para organizar os obstáculos.

### Luiza — Tubarão e cenas especiais

**Arquivos:** `tubarao.py`, `cenas_tubarao.py`

Responsável pelo comportamento do tubarão e pelas cenas relacionadas aos momentos especiais da partida.

Principais responsabilidades:

- Implementar o comportamento e a movimentação do tubarão.
- Controlar a distância entre o tubarão e o jogador.
- Gerenciar as alterações de comportamento provocadas pelas ações do jogador e pelos objetos coletados.
- Implementar a perseguição e a captura do jogador.
- Desenvolver as cenas de captura e vitória.
- Integrar os efeitos visuais e sonoros relacionados ao tubarão.

### Trabalho coletivo

**Arquivos:** `config.py`, `testes/`, `README.md`

Algumas partes foram compartilhadas entre os integrantes:

- `config.py`: reúne as constantes e configurações gerais do jogo, como dimensões da tela, velocidades, tempo de partida, metas e cores.
- `testes/`: reúne os testes utilizados para verificar o funcionamento dos diferentes sistemas.
- `README.md`: documenta o projeto, sua execução, organização e desenvolvimento.

---

## 🧪 Testes

O projeto possui uma pasta `testes/`, contendo o arquivo `testar.py`, desenvolvido para verificar o funcionamento de diferentes partes do jogo.

Entre os aspectos verificados estão:

- Herança entre as classes dos objetos do mar.
- Funcionamento dos coletáveis e obstáculos.
- Movimentação do jogador.
- Funcionamento da perspectiva.
- Interação com as telas.
- Condições relacionadas ao funcionamento da partida.

Para executar os testes, utilize:

```bash
py -3.13 testes/testar.py
```

---

## 🚨 Desafios e aprendizados

Durante o desenvolvimento do projeto, a equipe enfrentou principalmente dois grandes desafios.

### Adaptação à Programação Orientada a Objetos

Uma das maiores dificuldades foi transformar os conhecimentos de Python adquiridos durante a disciplina em uma estrutura organizada utilizando Programação Orientada a Objetos.

Foi necessário compreender como dividir o jogo em classes e objetos, estabelecer relações de herança e organizar os métodos e responsabilidades de cada parte do sistema.

### Integração do código com Git e GitHub

Outro desafio importante foi aprender a trabalhar com Git e GitHub em equipe.

Como cada integrante desenvolveu partes diferentes do jogo, foi necessário garantir que os arquivos funcionassem em conjunto, respeitando as dependências entre os módulos. Esse processo exigiu atenção à integração das implementações individuais e à resolução de conflitos e erros que poderiam comprometer o funcionamento do projeto.

### Lições aprendidas

- **Aplicação prática da POO:** o desenvolvimento permitiu compreender melhor como os conceitos de classes, objetos, herança e polimorfismo podem ser utilizados na construção de um programa maior.
- **Trabalho em equipe:** a divisão de responsabilidades exige comunicação e conhecimento sobre as partes desenvolvidas pelos outros integrantes.
- **Organização e integração:** compreender as dependências entre os arquivos e utilizar corretamente as ferramentas de versionamento é fundamental para manter o projeto funcionando.
- **Aprendizado na prática:** desenvolver um jogo completo permitiu aplicar os conteúdos da disciplina em situações que exigiram planejamento, organização e resolução de problemas.

---

## 📸 Demonstração

A seguir, algumas capturas de tela que mostram as principais etapas e situações do jogo.

### Menu inicial

![Menu inicial](docs/capturas/menu.png)

### Gameplay

![Gameplay](docs/capturas/gameplay.png)

### Captura pelo tubarão

![Tela de captura](docs/capturas/captura.png)

### Derrota por tempo

![Derrota por tempo](docs/capturas/derrota_tempo.png)

### Vitória

![Tela de vitória](docs/capturas/vitoria.png)

---

## 💻 Instalação e execução

É necessário ter **Python 3.13** instalado.

### Instalar as dependências

Na pasta principal do projeto, execute:

```bash
py -3.13 -m pip install -r requirements.txt
```

### Executar o jogo

```bash
py -3.13 main.py
```

### Executar os testes

```bash
py -3.13 testes/testar.py
```

---

**Operação Boa Viagem — Cuidar do mar também é uma missão! 🦈🌊**
