# Pasta de assets (imagens e sons)

Dono: **João** (arte, sons e mapa da fase) — não mexe em código.

É só salvar os arquivos aqui com os nomes da tabela. Quem programa cada parte
vai carregar essas imagens e sons pelo `recursos.py` (da Clara).

O jogo procura os arquivos abaixo. A ideia combinada é: **se um arquivo não existir, o jogo continua
funcionando** e desenha um retângulo colorido no lugar (ou fica sem aquele som).
Então dá para ir colocando os arquivos aos poucos.

Use **exatamente** estes nomes (letras minúsculas, sem acento, sem espaço).

## Imagens: `assets/imagens/` (PNG com fundo transparente)

| Arquivo | O que é | Onde é usado |
|---|---|---|
| `jogador.png` | personagem de costas, na prancha | jogador.py |
| `jogador_mergulho.png` | personagem mergulhando | jogador.py |
| `tubarao.png` | tubarão inteiro (aparição do início) | tubarao.py |
| `barbatana.png` | só a barbatana | tubarao.py |
| `lata.png` | lata | coletaveis.py |
| `saco.png` | saco plástico | coletaveis.py |
| `garrafa.png` | garrafa de vidro (turbo) | coletaveis.py |
| `boia.png` | boia | obstaculos.py |
| `piche.png` | mancha de piche (bem achatada) | obstaculos.py |
| `icone_lata.png`, `icone_saco.png` | ícones pequenos para o placar | hud.py |
| `horizonte.png` | orla de Boa Viagem ao fundo (opcional) | fase.py |
| `fundo_menu.png` | fundo do menu (opcional) | telas.py |
| `captura_1.png`, `captura_2.png`... | quadros da cena de captura (opcional) | cenas_tubarao.py |

Dica de pixel art: desenhe pequeno (ex.: 32x32 ou 64x64). O jogo estica a imagem
para o tamanho certo. Desenhe cada objeto **visto de trás/de frente**, com a base
do objeto encostando na parte de baixo da imagem.

## Sons: `assets/sons/`

| Arquivo | O que é |
|---|---|
| `menu.ogg` | música do menu |
| `tema.ogg` | música normal durante o jogo |
| `tensao.ogg` | música de tensão (tubarão perto) |
| `vitoria.ogg` | música da vitória |
| `derrota.ogg` | música da derrota por tempo |
| `coleta.wav` | pegar lata/saco |
| `turbo.wav` | pegar garrafa |
| `boia.wav` | bater na boia |
| `piche.wav` | passar no piche |
| `mergulho.wav` | mergulhar |
| `mordida.wav` | tubarão pegou |

Músicas em `.ogg` funcionam melhor no pygame (mp3 às vezes dá problema). Para
converter, dá para usar o Audacity (grátis).

## Créditos (OBRIGATÓRIO para música/som de terceiros)

Só use sons e músicas **livres de direitos autorais** (ex.: sites como
OpenGameArt, Freesound, Pixabay Music, ou a biblioteca de áudio do YouTube).
Anote aqui de onde veio cada um e a licença:

| Arquivo | Autor | Site | Licença |
|---|---|---|---|
| (exemplo) `tensao.ogg` | Fulano | opengameart.org/... | CC0 |
