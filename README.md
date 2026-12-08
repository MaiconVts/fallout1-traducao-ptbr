# Fallout 1 em português do Brasil

Tradução completa e dublagem do Fallout 1 (1997) para o português do Brasil. Todo o texto do jogo foi
traduzido, os 21 personagens com rosto animado e o Narrador ganharam voz em português, com a boca
sincronizada à fala, e os dois vídeos com narração foram remixados com a voz nova.

[![Release](https://img.shields.io/github/v/release/MaiconVts/fallout1-traducao-ptbr?label=download)](https://github.com/MaiconVts/fallout1-traducao-ptbr/releases/latest)
[![Código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-blue)](LICENSE)
[![Conteúdo: CC BY-NC-SA 4.0](https://img.shields.io/badge/conte%C3%BAdo-CC%20BY--NC--SA%204.0-lightgrey)](LICENSE-CONTEUDO.md)

## O que vem no pacote

| | |
|---|---|
| Texto | 695 arquivos e 36.526 entradas: diálogos, itens, interface, Pip-Boy, legendas, finais, citações e créditos |
| Vozes | 21 personagens e o Narrador, 1.577 arquivos de fala, cada personagem com uma voz própria |
| Sincronia labial | 1.538 arquivos `.LIP` novos, gerados a partir do áudio em português |
| Vídeos | Abertura (`INTRO.MVE`) e recado do Supervisor (`OVRINTRO.MVE`) com a narração em português |
| Interface | 36 telas e botões com o texto redesenhado |

A terminologia segue a tradução oficial brasileira da Bethesda para Fallout 4 e Fallout 76: Vault é Refúgio,
Overseer é Supervisor, Deathclaw é Destroçador, Ghoul é Necrótico. Nomes de pessoas e lugares do Fallout 1
ficam como no original.

## Instalação

1. Baixe o `fallout1-ptbr.zip` no [último release](https://github.com/MaiconVts/fallout1-traducao-ptbr/releases/latest) e descompacte.
2. No Windows, dois cliques em `INSTALAR.bat`. No Linux e no macOS, `bash instalar.sh`.
3. Abra o jogo.

O instalador encontra o jogo sozinho (Steam, GOG, Proton, Wine, Heroic, Lutris, CrossOver, fallout1-ce),
guarda uma cópia de tudo o que vai substituir e pode ser desfeito com o `DESINSTALAR.bat` ou o
`desinstalar.sh`. Nenhum `.DAT` do jogo é alterado. A instalação manual, o detalhe do que muda na pasta e os
problemas comuns estão em [docs/instalacao.md](docs/instalacao.md).

É preciso ter o Fallout 1 original. O pacote funciona com o patch de alta resolução.

## Como foi feito

**Tradução.** A base é o texto em inglês extraído do próprio jogo. A tradução foi feita por lotes, separados por
lugar do jogo, com modelos de linguagem guiados por um glossário fixo e por regras de estilo, e cada lote passou
por um validador automático do formato e por uma revisão independente. A revisão leu 37.952 entradas e corrigiu
1.835. Os termos oficiais vêm dos textos em português do Fallout 76, consultados por script. Detalhes em
[docs/traducao.md](docs/traducao.md) e no [glossário](biblia/glossario.md).

**Dublagem.** As vozes são sintéticas, geradas com os modelos de voz do Gemini, uma voz exclusiva por
personagem e nenhuma clonada dos atores originais. Cada personagem foi gravado de uma vez, num único pedido,
para a voz não variar entre falas. Depois vieram o tratamento de cada voz (altura, timbre, rouquidão, volume
igual ao das falas originais), o corte em falas por reconhecimento de fala, a conferência de cada fala, a
codificação no formato do jogo e a geração da sincronia labial. Detalhes em [docs/dublagem.md](docs/dublagem.md)
e no [mapa de vozes](biblia/vozes.md).

**Ferramentas.** Os formatos do jogo (`.msg`, `.ACM`, `.LIP`, `.MVE`, `.FRM`, `.DAT`) são lidos e escritos por
scripts próprios em Python, descritos em [docs/pipeline-tecnico.md](docs/pipeline-tecnico.md).

## Estrutura do repositório

```
pacote/       o que é instalado: DATA/ e os instaladores (é o conteúdo do ZIP do release)
traducao/     fonte da tradução: um JSON por arquivo do jogo, com o inglês e o português lado a lado
dublagem/     roteiro falado de cada personagem (falas.json), fichas de voz e parâmetros do tratamento
biblia/       glossário de termos e mapa de vozes
pipeline/     scripts de extração, montagem, validação, voz, corte, sincronia labial, vídeo e pacote
docs/         instalação, metodologia da tradução e da dublagem, detalhes técnicos
```

Os arquivos originais do jogo não fazem parte do repositório. Para refazer qualquer etapa a partir da fonte, é
preciso extraí-los do próprio jogo, como descrito em [docs/pipeline-tecnico.md](docs/pipeline-tecnico.md).

## Contribuições

Erros de tradução, falas com problema e relatos de instalação podem ser enviados pelas
[issues](https://github.com/MaiconVts/fallout1-traducao-ptbr/issues). O repositório não recebe pull requests.

## Licença

O código (scripts e instaladores) está sob a licença [MIT](LICENSE). A tradução, a dublagem e a documentação
estão sob a [CC BY-NC-SA 4.0](LICENSE-CONTEUDO.md): podem ser compartilhadas e adaptadas com crédito, sem
uso comercial e sob a mesma licença.

Fallout pertence à Bethesda Softworks. Este é um projeto de fã, sem fins lucrativos e sem ligação com a
Bethesda ou a Interplay.
