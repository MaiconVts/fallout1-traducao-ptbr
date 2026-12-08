# Como a tradução foi feita

Este documento descreve o método da tradução de texto do Fallout 1: de onde veio o texto-base, como a terminologia foi fixada, quais regras de estilo e de formato valeram, como o trabalho foi dividido e conferido e o que foi feito com as imagens de interface. O resultado são 695 arquivos e 36.526 entradas traduzidas, mais as citações e os créditos do jogo, com o validador sem nenhum erro.

A dublagem parte deste texto e está descrita em [dublagem.md](dublagem.md). Os formatos e os scripts estão em [pipeline-tecnico.md](pipeline-tecnico.md).

## Texto de partida

A tradução parte só do inglês do jogo original. O texto vem de dentro do `MASTER.DAT` da versão Steam, mais três arquivos que o patch de alta resolução deixa soltos em `DATA/TEXT/ENGLISH` (`RAZOR.MSG`, `PROTO.MSG` e `ScrnSet.msg`), que valem no lugar dos equivalentes do `MASTER.DAT`. Nenhuma tradução anterior, nem a de um mod de fãs que existia para o jogo, serviu de base ou de consulta.

Os 694 arquivos ingleses foram extraídos e remontados com o próprio inglês como teste do processo de montagem. Todos saíram idênticos byte a byte aos originais, o que garante que a ferramenta só muda o que se pede que mude.

## Terminologia

A regra central é seguir a tradução oficial em português do Brasil da Bethesda para o Fallout 4 e o Fallout 76, que compartilham a mesma equipe e os mesmos termos. O que a versão oficial traduz, a tradução traduz do mesmo jeito: Vault é Refúgio (masculino, "o Refúgio 13"), Overseer é Supervisor, Deathclaw é Destroçador, Ghoul é Necrótico, Radscorpion é Escorpião Radioativo, Super Mutant é Supermutante, Caps são Tampas, Raiders são Invasores, Wasteland é "os Ermos". O que a versão oficial deixa em inglês fica em inglês: Pip-Boy, Stimpak, RadAway, Brahmin, Vault-Tec. Palavra inventada ou desconhecida do público não entra.

Os textos de localização do Fallout 76 (`SeventySix - Localization.ba2`, formato BTDX) foram lidos e os pares inglês-português, pareados pelo identificador de cada texto, foram reunidos num único arquivo JSON. Esse conteúdo pertence à Bethesda e não faz parte do repositório; o arquivo de pares fica fora dele, e os scripts que o recriam estão no repositório vizinho `fallout1-ptbr-site`, em `fontes/fallout76`.

A consulta é feita por linha de comando:

```
python pipeline/termo_oficial.py "Power Armor" "Deathclaw"
python pipeline/termo_oficial.py --contem "wasteland" --max 15
```

A primeira forma procura o nome exato e mostra as traduções oficiais com a contagem de ocorrências. A segunda lista frases inteiras que contêm a palavra, em inglês e português, o que ajuda a decidir gênero, artigo, plural e uso. O script procura o arquivo de pares na variável de ambiente `FO76_PARES`, depois em `extraido/fo76/` e por último em `../fallout1-ptbr-site/fontes/fallout76/`.

Os termos escolhidos estão em [../biblia/glossario.md](../biblia/glossario.md). Ele marca cada entrada como oficial (forma encontrada na localização da Bethesda) ou sem oficial (a localização não tem o termo; foi escolhido um equivalente em português comum, por analogia). A maior parte dos nomes de facções do Fallout 1, das vantagens, dos traços e da interface do menu não existe no Fallout 4 ou 76 e cai na segunda categoria. A localização oficial também não traz "Followers of the Apocalypse", "Children of the Cathedral", "the Master", "Citadel", "Steel Plague" e "Centaur".

### O que fica em inglês

Nomes próprios de pessoas e lugares do Fallout 1 ficam em inglês: Shady Sands, Junktown, Hub, Necropolis, Boneyard, Adytum, as facções Khans, Vipers, Blades, Regulators, Gun Runners, Far Go Traders, Crimson Caravan e Water Merchants, e os nomes dos personagens. Grupos descritivos seguem a forma oficial quando ela existe (Irmandade do Aço) e, quando não existe, o português comum: Prole da Catedral, Seguidores do Apocalipse, o Mestre.

## Estilo

O texto é português do Brasil, natural e falado, e cada personagem mantém o tom definido no glossário: gíria, formalidade, erro de propósito. O glossário descreve o tom dos personagens com voz e dos principais sem voz.

- **Gênero com o jogador.** O jogador pode ser homem ou mulher, então toda fala dirigida a ele evita marca de gênero: "você voltou sem nenhum arranhão" em vez de "inteiro", "você é a nossa salvação" em vez de "um herói". Onde o jogo tem duas versões de uma fala (por exemplo `laura0m` e `laura0f`), cada versão usa o seu gênero.
- **Erro de propósito.** Personagem de inteligência baixa e supermutantes simplórios falam errado no original; em português continuam falando errado.
- **Palavrão.** Mesma força do original.
- **Números e medidas.** Como no original no texto escrito; por extenso nas falas que serão ditas em voz alta.
- **Pontuação.** Aspas retas, reticências com três pontos, hífen simples para gagueira, sem travessão, sem emoji e sem nenhum caractere fora do Windows-1252.
- **Rubricas** como `[The Overseer sighs]`: em fala com voz viram direção de estilo para o áudio; em texto sem voz são traduzidas entre colchetes.
- **Texto de interface** tem limite de largura (rótulos do inventário, da ficha do personagem, siglas de atributos). O glossário lista onde há limite e onde não há, e o validador avisa quando um rótulo passa do espaço.

## Formato técnico

Cada linha de um `.msg` tem a forma `{número}{som}{texto}`, em Windows-1252 (cp1252). Só o terceiro campo muda: número e nome do som ficam idênticos ao original. Não se quebra linha dentro da fala, porque o jogo quebra sozinho, e as variáveis e marcações do jogo (nome do jogador, valores, `%s`, `%d`, `$`, `@`) ficam intactas e na mesma quantidade.

Em vez de editar os `.msg` diretamente, cada arquivo do jogo tem um JSON de trabalho em `traducao/trabalho/<PASTA>/<ARQUIVO>.json`, com as entradas `{"i", "n", "som", "en", "pt"}`: posição, número, som, inglês original e português. Quem traduz preenche só `pt`. O `pipeline/msg_json.py montar` remonta o `.msg` a partir do inglês, trocando apenas o texto, de modo que a estrutura do arquivo fica intacta por construção. A montagem falha se faltar tradução, se o texto tiver chave `{}` ou se houver caractere fora do cp1252.

O `pipeline/validar_msg.py` compara cada arquivo montado com o inglês e confere números, nome do som, chaves, codificação, marcadores, texto vazio e tamanho dos rótulos:

```
python pipeline/msg_json.py montar --todos
python pipeline/validar_msg.py traducao/saida --sem-aviso-igual
```

O resultado final da montagem e do validador sobre todos os arquivos é zero erros.

## Como o trabalho foi dividido e conferido

O jogo foi dividido em lotes por lugar, na ordem em que o jogador os encontra: Refúgio 13 e Shady Sands primeiro, depois Junktown, Hub, e assim por diante. A divisão está em `traducao/lugares.json`. Cada lote junta todos os textos em inglês daquele lugar, e não só as falas com voz: diálogos, descrições de objetos, nomes de personagens e de itens, mensagens de script.

Cada lote passou por três etapas:

1. **Tradução.** Um modelo de linguagem traduziu os arquivos do lote seguindo o glossário e as regras de estilo, e registrou no fim os termos novos que o glossário não cobria.
2. **Validação automática.** Montagem e validador rodaram sobre o lote, e nada passou adiante com erro.
3. **Revisão independente.** Outro modelo, sem ter participado da tradução, releu o lote inteiro contra o inglês, corrigiu o que encontrou e relatou o que corrigiu por tipo.

Os termos novos relatados pela tradução, 217 itens, foram consolidados na seção 11 do glossário. Uma varredura por script nos 694 JSON de trabalho (35.220 pares inglês-português) procurou o mesmo termo inglês traduzido de formas diferentes entre lotes, e as divergências foram unificadas.

A revisão cobriu os 43 lotes: 37.952 entradas lidas e 1.835 corrigidas. O tipo de cada correção, nas categorias do relatório:

| Tipo | Correções |
|---|---|
| Gênero (marca de gênero dirigida ao jogador, ou gênero errado de um termo) | 623 |
| Terminologia (forma diferente da oficial ou do glossário) | 547 |
| Tom e naturalidade | 394 |
| Sentido (tradução que dizia outra coisa) | 160 |
| Técnico (marcador, tamanho, formato) | 64 |

As 47 restantes ficaram em categorias menores, como trechos do inglês omitidos na tradução. Gênero e terminologia somam cerca de dois terços das correções.

## Imagens de interface

Parte do texto do jogo não está nos `.msg`, mas desenhada dentro de imagens `.FRM`: botões, painéis, o nome dos meses, as telas de criação de personagem. Foram redesenhadas 36 imagens, descritas em `traducao/arte.json` (85 caixas de texto no total). Cada item guarda o arquivo, o quadro, a caixa de texto na imagem, o texto em inglês e o português.

O processo, em `pipeline/arte.py`, localiza o texto original pela máscara dentro da caixa, apaga o texto com o fundo vizinho mais próximo e desenha o português com uma fonte TrueType reduzida à altura do original, usando só as cores já presentes no texto antigo. As imagens novas são gravadas fora do repositório e instaladas em `DATA/ART/INTRFACE/`; as versões de alta resolução (`HR_*`) vão para `DATA/art/intrface/`. Ler e regravar um `.FRM` sem alteração reproduz o arquivo byte a byte.

Algumas imagens continuam em inglês: telas de ajuda, avisos do elevador, anúncios, o bilhete do PIP2 e cartazes do mapa da cidade. As pastas `ART/INVEN`, `ART/ITEMS` e `ART/SCENERY` não foram varridas atrás de texto desenhado.

## Citações e créditos

Dois arquivos de texto fora do formato `.msg` também foram traduzidos: as citações que o jogo exibe (`QUOTES.TXT`) e os créditos (`CREDITS.TXT`). Ficam em `traducao/extra/` e entram no pacote junto com os demais textos.

## Falas com voz

O texto traduzido de um personagem com voz é a base da fala dublada. O texto falado é gerado a partir do `.msg` final, e não o contrário; se a dublagem exige uma adaptação, o texto escrito é ajustado junto, para que a legenda e a voz batam. O que isso muda na prática (números por extenso, rubricas como estilo) está em [dublagem.md](dublagem.md).

## Pontos a conferir jogando

A instalação do texto e o teste dentro do jogo são a última etapa. Os pontos que a conferência automática não alcança são as frases montadas por pedaços do `COMBAT.MSG` e do `PROTO.MSG` (entradas 518 a 533), a largura dos rótulos do inventário e da ficha, as siglas dos atributos, os acentos na fonte do jogo e as palavras-chave que o jogador digita na pergunta "me fale sobre".

Instalação do pacote: [instalacao.md](instalacao.md).
