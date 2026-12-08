# Como a dublagem foi feita

A dublagem cobre os 21 personagens com rosto animado do Fallout 1 (os "talking heads") e o Narrador, ao todo 22 vozes. O resultado são 1.577 arquivos de fala `.ACM`, 1.538 arquivos de sincronia labial `.LIP` e os dois vídeos que têm fala (`INTRO.MVE` e `OVRINTRO.MVE`) remixados em português. O texto falado vem da tradução final, descrita em [traducao.md](traducao.md); os formatos e os scripts estão em [pipeline-tecnico.md](pipeline-tecnico.md).

## Quem tem voz

| Personagem | Pasta de fala no jogo | Voz (Gemini) |
|---|---|---|
| Narrador | NARRATOR | Algenib |
| Supervisor (Overseer) | OVRSR | Schedar |
| Aradesh | ARDSH | Charon |
| Tandi | TANDI | Leda |
| Killian Darkwater | KILLN | Orus |
| Gizmo | GIZMO | Algieba |
| Harold | HARLD | Enceladus |
| Set | SETTT | Fenrir |
| Harry | HARRY | Umbriel |
| Decker | DEKKR | Zubenelgenubi |
| Butch Harris | BUTCH | Puck |
| Loxley | LOXLY | Sadaltager |
| Jain | JAINN | Kore |
| Laura | LAURA | Achernar |
| Morpheus | MORPH | Rasalgethi |
| Nicole | NICOL | Sulafat |
| Cabbot | CABBT | Achird |
| Rhombus | RHOMB | Sadachbia |
| Vree | VVREE | Erinome |
| John Maxson | MAXSN | Alnilam |
| Tenente (Lieutenant) | LIEUT | Iapetus |
| O Mestre (The Master) | MASTR | Gacrux |

As pastas ficam em `DATA/SOUND/SPEECH/` e o nome de cada arquivo é o campo de som da linha do `.msg`. A tabela completa, com perfil, pós-processamento e o que cada voz recebeu depois da geração, está em [../biblia/vozes.md](../biblia/vozes.md).

O Narrador fala a abertura e os slides dos finais; o Supervisor, além dos diálogos, fala o vídeo `OVRINTRO`. Os vídeos `BOIL1` a `BOIL3` (avisos sobre a água) não têm voz no original, só legenda, e não foram gravados.

## Vozes

As vozes são as vozes pré-prontas do Gemini TTS, as 30 disponíveis, cada uma com a descrição que a API dá ("Gravelly", "Smooth", "Firm"). Nenhuma voz foi clonada, e menos ainda a dos atores do jogo original. Cada personagem recebeu uma voz exclusiva: nenhum `voiceName` se repete.

Faltavam vozes: as 16 vozes masculinas do Gemini foram todas usadas. Quando duas vozes soavam parecidas, a diferença veio do pós-processamento (altura, equalização, rouquidão), aplicado de preferência aos personagens menos importantes. Os principais ficaram o mais perto possível da voz pura.

## Modelos e a regra do personagem inteiro

Foram avaliados três modelos de síntese de voz do Gemini:

| Modelo | Maior pedido medido | Observação |
|---|---|---|
| `gemini-3.8-flash-tts` | 9 min 47 s, gerados em 44 s | Teto não encontrado. API Interactions |
| `gemini-3.8-flash-lite-tts` | 26 min, gerados em 105 s | Sem perda. API Interactions |
| `gemini-3.1-flash-tts-preview` | 1,4 min (10 falas) | Recusa com `SAFETY` a partir de umas 17 falas, mesmo com os filtros em `BLOCK_NONE` |

Na produção final as 22 vozes foram gravadas no `gemini-3.8-flash-tts`. O `gemini-3.8-flash-lite-tts` havia sido reservado para os personagens secundários, mas não foi necessário, e o `gemini-3.1-flash-tts-preview` não foi usado. Também foi testado, como reserva, um modelo local (Chatterbox) clonando a voz já gerada pelo Gemini: o acerto do texto medido por reconhecimento de fala foi equivalente, mas ele não entrou na produção.

A regra que organiza todo o trabalho é que **um personagem é um pedido, num modelo só, inteiro**. Cada voz foi gerada de uma vez, com todas as suas falas, e nunca frase a frase nem completada com outro modelo. A razão é a consistência: pedidos separados, ou modelos diferentes, produzem pequenas diferenças de timbre, ritmo e energia entre falas do mesmo personagem, e num diálogo longo essas diferenças aparecem. Pela mesma razão, o conserto de um defeito é regravar o personagem inteiro, no mesmo modelo, e não só a fala com problema. Quando a cota diária de um modelo acaba, a produção espera a cota voltar em vez de trocar de modelo. Os pedidos seguem um a um, com intervalo de 60 segundos e revezamento de chaves de API, por causa dos limites de requisição.

## O que cada pedido leva

Cada fala vai ao modelo com três camadas de direção, escritas em português:

1. **Ficha do falante**, em `dublagem/fichas.json`: nome, papel, sexo, idade aparente, tom, timbre, ritmo e `voiceName`. É a mesma em todos os pedidos do personagem. A geração usa temperatura baixa (0,3) para manter a voz estável.
2. **Ritmo global**: solene, com respiro antes das viradas, nunca arrastado nem acelerado para caber no tempo, sempre em voz plena. O estilo evita as palavras "sussurro" e "voz mais baixa", porque o modelo tende a soprar; pede-se "voz baixa e próxima, em voz plena".
3. **Estilo da fala**: a direção específica daquela frase, como onde respirar, que palavra pesa, o que muda no meio.

Nos modelos 3.8 (API Interactions) cada fala é uma parte de texto com uma anotação `speech_metadata` que leva o falante e o estilo, e o estilo é a junção das três camadas. O formato do pedido está em [pipeline-tecnico.md](pipeline-tecnico.md).

Os nomes próprios ficam em inglês e são pronunciados em inglês (Hub, Junktown, Shady Sands, Vault-Tec); os termos traduzidos seguem a forma oficial (Refúgio, Supervisor, Destroçador).

## Texto falado

O `dublagem/<personagem>/falas.json` não é escrito à mão: o `pipeline/falas_do_msg.py` o gera a partir do `.msg` final de cada personagem, uma fala por som, na ordem do arquivo, usando o texto da primeira ocorrência quando o mesmo som aparece em vários números. Nessa passagem:

- números e siglas viram texto por extenso ("dois mil e setenta e sete", "Refúgio Treze");
- rubricas como `[Gizmo ri.]` saem do texto e vão para o campo de estilo;
- a fala que começa com "Não" recebe no estilo a instrução de começar dizendo a palavra "Não" com clareza. O modelo engoliu um "Não" inicial duas vezes durante a produção, uma delas com sentido invertido, e a regra existe por isso;
- o gênero é neutro com o jogador, e as falas que o jogo separa por gênero (Laura e Tandi) têm cada uma o seu.

Hesitações e gagueira ("uh", "hum") saem suavizadas pelo modelo. É uma perda leve de estilo, aceita.

## Pós-processamento

O áudio bruto de cada voz passa pelo `pipeline/pos_vozes.py`, que não muda a duração nem os tempos das falas, para que o corte por reconhecimento de fala continue valendo. O que se aplica a cada voz está na coluna de pós-processamento de [../biblia/vozes.md](../biblia/vozes.md): ajuste de altura por `rubberband` sem alterar a velocidade (por exemplo −1 semitom no Gizmo, no Harold, no Rhombus e no Maxson, −2 no Lieutenant e −4 no Harry), equalização e rouquidão por distorção leve com corte de agudos (Harold e Set, o segundo mais áspero e com chiado).

O Mestre recebe três camadas da mesma fala, gerada uma vez: a original (feminina, humana), uma 7 semitons mais grave e uma 12 semitons mais grave com efeito metálico. O volume de cada camada oscila ao longo da fala, de modo que ora domina a voz humana, ora a masculina, ora a máquina, sem que nenhuma fique muda. Pequenos atrasos entre as camadas (de 7 a 13 ms) dão efeito de coro, e uma reverberação curta as põe no mesmo espaço.

Por último, o volume é igualado ao das falas originais do jogo, medido em cerca de −14 LUFS. As vozes processadas ficaram entre −14,4 e −16,6 LUFS integrados, o que depende também do limite de pico aplicado.

## Corte em falas

O modelo devolve um áudio longo por personagem e não garante a pausa pedida entre as falas, então o corte não pode se apoiar só em silêncios: um corte por pausas chegou a deslocar 69 de 93 falas do Supervisor em até 12 segundos. O corte é feito por reconhecimento de fala:

1. O faster-whisper (modelo `medium`, em português, com carimbo de tempo por palavra) transcreve o áudio inteiro.
2. Texto e transcrição são normalizados do mesmo jeito (minúsculas, sem acento, separados em tudo que não é letra ou número) e as duas sequências de palavras são alinhadas. Para cada fala se guarda a primeira e a última palavra alinhada.
3. O corte entre uma fala e a seguinte cai no ponto de menor energia entre a última palavra de uma e a primeira da outra. Se o vão for menor que 0,15 s, ele é alargado.
4. O reconhecimento às vezes pula um trecho que tem voz. Dois scripts tratam disso: `buracos_asr.py` acha os trechos com mais de 2 s sem palavra reconhecida e com energia de fala, e `remendar_asr.py` retranscreve cada um e remenda a transcrição antes do corte.

Cada fala é depois aparada nas pontas, reamostrada para 22.050 Hz e codificada em `.ACM`. Nomes de som com mais de oito letras viram nomes 8.3 (`Over_61aS` vira `OVER_61A.ACM`), com cópia no nome inteiro.

## Auditoria

Um acerto alto do reconhecimento por fala não basta: uma fala sem o "Não" ainda reconhece quase todas as palavras. Por isso cada fala cortada é retranscrita sozinha e comparada com o texto. Se faltar uma negação (não, nunca, nem, nada, ninguém, sem, jamais, nenhum) ou três ou mais palavras, a fala é marcada. Nomes em inglês que o reconhecedor escreve errado e gagueira de propósito aparecem como suspeitas, mas não são defeito, e a triagem as separa.

O resultado sobre as 22 vozes: um defeito real em 1.538 falas, a fala HROLD54 do Harold, que saiu sem o "Não" inicial e invertia o sentido. Seguindo a regra do personagem inteiro, o Harold foi regravado por completo no mesmo modelo. As demais suspeitas eram nomes em inglês, números em algarismo, contrações como "tá" e "pra" e hesitações suavizadas.

Os `.ACM` também são conferidos por decodificação no ffmpeg, amostra a amostra contra o sinal que o codificador esperava, com relação sinal-ruído média perto de 38 a 40 dB.

## Formato `.ACM`

O jogo usa áudio `.ACM` da Interplay, mono a 22.050 Hz, com o cabeçalho dizendo dois canais (os arquivos originais são assim, e o jogo os lê como mono). Para escrever o formato foi preciso um codificador próprio, em Python: nível 0, quantização adaptativa de 7 bits por bloco de 256 amostras, abaixo dos 8 bits por amostra que o decodificador aceita. A fidelidade medida é de cerca de 38 dB. O código e o cabeçalho estão em [pipeline-tecnico.md](pipeline-tecnico.md).

## Sincronia labial

Os rostos animados usam um `.LIP` ao lado de cada `.ACM`, com a sequência de formas da boca. Como a fala nova tem outra duração e outros fonemas, o `.LIP` original não serve, e `pipeline/gerar_lip.py` gera um novo para cada fala:

- o envelope de energia do áudio, em janelas de 10 ms, dá os núcleos das sílabas (picos do envelope suavizado, com pelo menos 80 ms entre si), e um silêncio de 120 ms ou mais fecha a boca;
- o texto da fala dá, para cada sílaba, a vogal e a consoante inicial, que são convertidas em um dos nove quadros de boca da cabeça animada;
- sílabas do texto e núcleos do áudio são casados por posição proporcional, e cada sílaba vira consoante, vogal e, se for longa, um quadro de meia boca.

O formato foi conferido nos 1.601 `.LIP` originais do `MASTER.DAT`. O Narrador não tem `.LIP` porque não tem rosto animado, o que explica 1.538 arquivos de sincronia para 1.577 de fala. Os sons do original que não aparecem em nenhum `.msg` (37 da Laura, 11 da Jain e alguns outros) nunca tocam no jogo e não receberam voz.

## Vídeos

A abertura (`INTRO.MVE`) e o recado do Supervisor (`OVRINTRO.MVE`) têm a voz misturada à música dentro do arquivo de vídeo. O método para trocar só a fala:

1. A voz original é separada do fundo com o Demucs (modelo `htdemucs`); o fundo é a soma das fontes menos a voz.
2. A narração nova, alinhada aos quadros em que cada legenda aparece, é misturada sobre o fundo. Cada fala é colocada no instante da legenda correspondente, com ajuste de velocidade só quando a fala em português é mais longa que o trecho (até cerca de 1,15). O desvio máximo entre a legenda e a fala ficou abaixo de um segundo.
3. Só a trilha de áudio DPCM do `.MVE` é recodificada no lugar, com o mesmo número de amostras. O vídeo fica byte a byte idêntico e a estrutura do arquivo não muda.
4. Os quadros de silêncio no meio do vídeo (opcode 9) são pulados também na recodificação, porque o ffmpeg os pula e a voz deslizaria se não fossem.

O trecho com música cantada da abertura mantém o áudio original. As legendas ficam em `TEXT/<idioma>/CUTS/INTRO.SVE`, no formato `quadro:texto`, a cerca de 14,99 quadros por segundo. Os vídeos novos vão soltos em `DATA/ART/CUTS/`, porque o jogo lê `DATA` antes do `MASTER.DAT`.

## Direitos

O repositório guarda só o que é novo: textos, fichas, scripts e o método. Não inclui áudio, vídeo ou texto originais do jogo, que ficam na cópia do jogo de cada pessoa. Instalação: [instalacao.md](instalacao.md).
