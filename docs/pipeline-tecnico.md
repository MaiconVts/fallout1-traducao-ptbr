# Pipeline técnico

Formatos do jogo, scripts de `pipeline/` e o fluxo completo, do texto em inglês ao pacote instalável. O método de tradução está em [traducao.md](traducao.md) e o da dublagem em [dublagem.md](dublagem.md).

## Texto
| Script | O que faz |
|---|---|
| `msg_json.py extrair <REL>` | Cria `traducao/trabalho/<REL>.json` a partir do inglês (`extraido/TEXT/ENGLISH/<REL>`) |
| `msg_json.py montar [<REL>...] [--todos]` | Remonta o `.msg` em cp1252 em `traducao/saida/`, trocando só o texto; falha se faltar tradução, tiver chave `{}` no texto ou caractere fora de cp1252 |
| `msg_json.py estado` | Arquivos e entradas traduzidos |
| `validar_msg.py <arquivo ou pasta> [--sem-aviso-igual] [--so-erros]` | Confere contra o inglês: números, som, chaves, cp1252, marcadores (`%s`, `$`, `@`...), texto vazio, tamanho de rótulos |
| `termo_oficial.py "<termo>"` / `--contem "<palavra>"` | Tradução oficial PT-BR da Bethesda (Fallout 76); arquivo de pares em `FO76_PARES`, `extraido/fo76/` ou `../fallout1-ptbr-site/fontes/fallout76/` |
| `instalar_texto.py [--idioma]` | Monta, valida, copia para `DATA/TEXT/PORTUGUESE/` e, com `--idioma`, põe `language=portuguese` |

- Teste do `msg_json`: os 694 arquivos ingleses, extraídos e remontados com o próprio inglês, saem idênticos byte a byte.
- Patch de alta resolução: `RAZOR.MSG`, `PROTO.MSG` e `ScrnSet.msg` soltos em `DATA/TEXT/ENGLISH` são a base (o original do `MASTER.DAT` fica em `extraido/orig-master/`).
- Dados oficiais da Bethesda: `SeventySix - Localization.ba2` do Fallout 76 (formato BTDX/GNRL; tabela de 36 bytes por arquivo; `.strings` terminado em zero, `.dlstrings`/`.ilstrings` com tamanho na frente), pareados por ID num único `en-ptbr.json`, que fica fora do repositório (conteúdo da Bethesda).

## Voz

## Scripts de voz (`pipeline/`)
| Script | Python | O que faz |
|---|---|---|
| `gerar_voz.py <falas.json> <ficha> <modelo> <saida.wav> [--sons A,B]` | qualquer | Um pedido ao Gemini (Interactions); `--sons` para refazer falas soltas |
| `asr.py <wav> <saida.asr.json> [threads]` | `PY_ASR`, `HF_HUB_OFFLINE=1` | faster-whisper com tempo por palavra |
| `cortar.py --wav --asr --falas --pasta --acm --chave [--sons] [--sem-instalar]` | `PY_AUDIO` (numpy) | Corta por ASR, codifica `.ACM`, confere no ffmpeg, instala e grava `cortes-asr.json`; alerta ASR baixo, nome inexistente e palavras faltando |
| `auditar.py --falas --acm [--sons]` | `PY_ASR` | Retranscreve cada `.ACM` isolado e aponta negação ou 3+ palavras faltando |
| `gerar_lip.py --acm-dir --pasta --saida [--falas --sons --conferir N]` | `PY_AUDIO` (numpy, PIL) | Gera o `.LIP` novo de cada `.ACM` PT (`--extrair` e `--validar-orig` para os originais). |
| `falas_do_msg.py [<voz> ...]` | qualquer | Gera `dublagem/<voz>/falas.json` do texto final: uma fala por som, números por extenso, rubricas e a regra do "Não" no estilo; o Narrador junta abertura (`intro/blocos.json`) e finais |
| `dublar_fila.py [--listar] [--so <voz>]` | qualquer | Fila: um pedido por voz inteira, 60 s entre pedidos, rodízio `api-1`/`api-2`, espera a cota voltar quando a API responde 429; estado em `dublagem/fila-estado.json` |
| `asr_todos.py [--paralelo N]` | qualquer (chama `PY_ASR`) | `asr.py` em todas as vozes: `bruto.wav` → `bruto.asr.json` |
| `buracos_asr.py [voz ...]` | `PY_AUDIO` | Acha trecho com voz que o ASR pulou (> 2 s sem palavra e > 0,6 s de energia de fala) |
| `remendar_asr.py <saída do buracos>` | `PY_ASR` | Retranscreve cada buraco e remenda o `.asr.json`; conferir palavra duplicada na borda |
| `pos_vozes.py [voz ...]` | `PY_AUDIO` | `bruto.wav` → `processado.wav` sem mudar a duração: altura, EQ, rouquidão, 3 camadas do The Master, ~-14 LUFS |
| `cortar_todos.py [--so v1,v2] [--paralelo N]` | qualquer (chama `PY_AUDIO` e `PY_ASR`) | `cortar.py` + `auditar.py --so-jogo` em todas as vozes; tira as falas só de vídeo; resumo em `dublagem/conferencia.md` |
| `remixar_mve.py separar\|montar\|estrutura\|checar\|relatorio intro\|ovrintro` | `PY_AUDIO` + Demucs (`DEMUCS_SITE`) | Troca só a trilha DPCM do `.MVE` pela voz PT alinhada às legendas; saída em `dublagem/videos/` |
| `empacotar.py [--saida <pasta>]` | qualquer | Preenche `pacote/DATA` com os arquivos prontos, ao lado dos instaladores, e grava o ZIP; para se faltar algo |
| `comum.py` | — | Caminhos (`FALLOUT_DIR` muda a pasta do jogo), tokenização, alinhamento, codificador `.ACM` |

## Fluxo completo da dublagem (na ordem)
1. `falas_do_msg.py` (texto final → `falas.json`);
2. `dublar_fila.py` (áudio bruto, uma voz por pedido);
3. `asr_todos.py`, depois `buracos_asr.py` e `remendar_asr.py` (sempre);
4. `pos_vozes.py`;
5. `cortar_todos.py` (corte, `.ACM` e auditoria; o resumo sai em `dublagem/conferencia.md`);
6. `gerar_lip.py` por voz (menos o Narrador);
7. `remixar_mve.py separar` e `montar` para `intro` e `ovrintro`;
8. `empacotar.py` e, no jogo, `INSTALAR.bat` ou `instalar.sh` de `pacote/` (ver [instalacao.md](instalacao.md)).

## Ambiente
Os scripts leem estas variáveis de ambiente:

| Variável | Para quê |
|---|---|
| `FALLOUT_DIR` | Pasta do jogo. Padrão: a instalação da Steam (`C:/Program Files (x86)/Steam/steamapps/common/Fallout`) |
| `PY_AUDIO` | Python com numpy, torch e PIL. `cortar_todos.py` o usa para rodar `cortar.py` |
| `PY_ASR` | Python com faster-whisper. Usado por `asr_todos.py`, `cortar_todos.py` e `remixar_mve.py` |
| `DEMUCS_SITE` | Opcional: pasta `site-packages` extra onde o demucs está instalado, se for outro ambiente |
| `HF_HUB_OFFLINE=1` | Com o modelo do faster-whisper já em cache, evita acesso à rede no ASR |
| `FO76_PARES` | Arquivo de pares inglês-português da localização oficial, para `termo_oficial.py` |
| `GEMINI_API_KEY` | Chave do Gemini, ou arquivos de chave em `~/.config/gemini/` |

Sem `PY_AUDIO` e `PY_ASR`, os scripts usam o Python que os executa. O jogo lê `DATA/` solto antes do `MASTER.DAT`. O faster-whisper roda em CPU com o modelo `medium` e `int8`. O Demucs roda na GPU; para escolher a placa, use `HIP_VISIBLE_DEVICES` ou `CUDA_VISIBLE_DEVICES`, e importe `demucs.pretrained.get_model` e `demucs.apply.apply_model` diretamente (o `demucs.api` falhou). Também são necessários `ffmpeg` (com `rubberband`, para as mudanças de altura) no `PATH`. Nenhum compilador C é preciso.

## Extrair do MASTER.DAT (DAT1)
- Diretório big-endian. Atributo `0x40` = LZSS, `0x20` = cru.
- LZSS do Fallout:
  - blocos com tamanho int16 BE (negativo = bloco cru);
  - anel de 4096 preenchido com espaços, `r=4078`;
  - bits de flag LSB primeiro;
  - offset = `b0 | ((b1 & 0xF0) << 4)`, comprimento = `(b1 & 0x0F) + 3`;
  - anel reinicia a cada bloco.
- Já extraído em `extraido/` (fora do git): `TEXT/ENGLISH/**` (696 arquivos), `ART/CUTS/*.MVE`, `SCRIPTS/SCRIPTS.LST`, `acm-por-pasta.json` (nomes dos `.ACM` originais por pasta de fala).

## Formato MSG
- Cada fala é `{número}{som}{texto}`, em cp1252. Fala com voz tem o campo `som` preenchido; o áudio fica em `SOUND/SPEECH/<PASTA>/<SOM>.ACM`.
- Pastas de fala: ARDSH, BUTCH, CABBT, DEKKR, GIZMO, HARLD, HARRY, JAINN, KILLN, LAURA, LIEUT, LOXLY, MASTR, MAXSN, MORPH, NARRATOR, NICOL, OVRSR, RHOMB, SETTT, TANDI, VVREE.
- O mesmo som pode aparecer em vários números: usar o texto da primeira ocorrência.

## Texto falado (`dublagem/<personagem>/falas.json`)
- Formato: `{"_nota": ..., "falas": [{"som", "estilo", "texto"}]}`, uma entrada por som único, na ordem do `.msg`.
- Números por extenso. Nomes em inglês. Gênero neutro com o jogador; falas por gênero (`_F`/`_M`) cada uma no seu gênero.
- Rubricas como `[Sigh]` vão para o `estilo`.

## Gerar no Gemini (um pedido por personagem)
- **Modelos 3.8 (API Interactions):** `POST https://generativelanguage.googleapis.com/v1beta/interactions`, cabeçalho `x-goog-api-key`.
  - Corpo:
    ```
    {model,
     input: [{type: "user_input",
              content: [ uma parte por fala:
                {type: "text", text: texto + "\n",
                 annotations: [{type: "speech_metadata", speaker: nome, style: ESTILO}]} ]}],
     response_format: {type: "audio"},
     generation_config: {temperature: 0.3, speech_config: [{voice: voiceName}]}}
    ```
  - `ESTILO` = `"<idade>, <sexo>; tom <tom>; timbre <timbre>; ritmo <ritmo>. <ritmoGlobal>. Pronúncia: <pronuncia>. Fala em português do Brasil. Nesta fala: <estilo>."`, com os campos de `dublagem/fichas.json`.
  - Resposta: juntar todos os objetos `type == "audio"` com `data` base64. Se não for RIFF, é PCM 24 kHz mono 16 bits.
- **3.1 (generateContent):** só pedidos curtos (até ~10 falas); pedidos com ~17 falas ou mais voltam `finishReason: SAFETY`, mesmo com os filtros em `BLOCK_NONE`.
- **Medido:**
  - 3.8 Flash TTS: 9 min 47 s num pedido, em 44 s.
  - 3.8 Flash Lite: 26 min num pedido, em 105 s.
  - Três pedidos rodam em paralelo.

## Cortar em falas (por ASR)
1. Rodar faster-whisper `medium` (CPU, `int8`, `language='pt'`, `word_timestamps=True`, `beam_size=5`, `condition_on_previous_text=False`) no áudio inteiro. Leva ~8 min por 10 min de áudio; dá para rodar vários em paralelo.
2. Tokenizar texto e ASR do mesmo jeito: minúsculas, sem acento (NFKD), dividir em tudo que não for `[a-z0-9]`. Isso parte hífens, como "Só-me-dá-o-chip".
3. Casar as duas sequências com `difflib.SequenceMatcher(autojunk=False)`. Para cada fala, guardar a primeira e a última palavra casada.
4. Corte entre a fala i e a seguinte: ponto de menor RMS (quadros de 10 ms, suavizados em 3) entre o fim da última palavra da fala i e o início da primeira da próxima. Se o vão for menor que 0,15 s, alargar 0,15 s para cada lado.
5. **Conferências:**
   - acerto do ASR por fala ≥ 0,6;
   - **auditoria de palavras faltando:** se faltar negação (não, nunca, nem, nada, ninguém, sem, jamais, nenhum/a) ou 3+ palavras, retranscrever o `.ACM` isolado e, se confirmar, refazer a fala. Nomes em inglês aparecem errados no ASR ("Shadesands", "Valt") e não são defeito.
6. Cortes ficam em `dublagem/cortes-asr.json`. O corte só por pausas errava até 12 s e não é usado.

## Codificar `.ACM` (codificador próprio, conferido no ffmpeg)
- **Por fala:**
  1. aparar as pontas onde |x| ≤ 300, deixando 60 ms;
  2. reamostrar de 24000 para 22050 com `ffmpeg -af aresample=22050:resampler=soxr`;
  3. fade de 110 amostras nas pontas;
  4. codificar;
  5. decodificar com `ffmpeg -i X.ACM -f s16le -`, interpretando como mono, e comparar amostra a amostra (tolerância de 1 amostra no fim).
- Nome igual ao original, em maiúsculas e em 8.3, em `DATA/SOUND/SPEECH/<PASTA>/`, com um `.LIP` novo ao lado (`gerar_lip.py`).
- Cabeçalho `<IiHHH`: `0x01032897`, nº de amostras (mono), canais = 2 (como os originais), 22050, `níveis | sub-blocos << 4`.
- Nível 0, R=256, quantização adaptativa de 7 bits. O decodificador recusa blocos acima de ~8 bits por amostra.

```python
class BW:  # escrita de bits LSB primeiro
    def __init__(s): s.buf=bytearray(); s.acc=0; s.n=0
    def w(s,v,c):
        s.acc|=(v&((1<<c)-1))<<s.n; s.n+=c
        while s.n>=8: s.buf.append(s.acc&255); s.acc>>=8; s.n-=8
    def fim(s):
        if s.n: s.buf.append(s.acc&255)
        return bytes(s.buf)
def acm(pcm,R=256,B=7):  # pcm: np.array int mono 22050
    n=len(pcm); hdr=struct.pack('<IiHHH',0x01032897,n,2,22050,0|(R<<4))
    bw=BW(); pad=np.concatenate([pcm.astype(int),np.zeros((-n)%R,int)]); rec=[]; lim=(1<<(B-1))-1
    for b in range(0,len(pad),R):
        blk=pad[b:b+R]; ma=int(np.abs(blk).max())
        val=math.ceil(ma/lim) if ma>lim else 1
        q=np.clip(np.round(blk/val),max(-(lim+1),-(32768//val)),min(lim,32767//val)).astype(int)
        mx=max(int(-q.min()),int(q.max())+1,1); pr=max(3,math.ceil(math.log2(mx))); bits=pr+1
        bw.w(pr,4); bw.w(val,16)
        if not q.any(): bw.w(0,5)
        else:
            bw.w(bits,5); base=1<<(bits-1)
            for v in q: bw.w(int(v)+base,bits)
        rec.append(q*val)
    return hdr+bw.fim(), np.concatenate(rec)[:n]   # bytes do arquivo, sinal esperado na decodificação
```

- Fidelidade medida: ~38 dB. O ffmpeg avisa ao drenar o fim do arquivo (o original não); o conteúdo bate. Um codificador por sub-bandas, como o do snd2acm, seria a alternativa se o jogo recusasse algum arquivo.

## Vídeos `.MVE` (abertura e cenas)
- **Estrutura:**
  - cabeçalho de 26 bytes;
  - blocos `<HH` (tamanho, tipo) e opcodes `<HBB` (tamanho, tipo, versão);
  - opcode 8 = áudio (`seq, mask, slen`), usando só quadros com `mask & 1`; os dados são 2 preditores int16 LE e depois bytes DPCM;
  - opcode 9 = silêncio.
  - Áudio 22050 Hz estéreo; vídeo a ~14,986 qps.
- **Tabela DPCM da Interplay:**
  - positivos 0..43, depois 47, 51, 56, …, 32589 (120 entradas);
  - `T[256-i] = -pos[i]`;
  - preditor limitado a int16.
- **Método:**
  1. separar a voz original com Demucs (htdemucs, na GPU); fundo = soma das fontes − voz;
  2. mixar a voz nova sobre o fundo;
  3. **recodificar só a trilha DPCM no lugar**: entrada da tabela mais próxima (busca binária), preditor = primeira amostra-alvo, mesmo número de amostras, vídeo intacto;
  4. **pular os quadros de opcode 9 no mapeamento**, porque o ffmpeg os ignora e a voz deslizaria.
  - Trecho com música cantada (o "Maybe" da abertura) fica com o áudio original.
- Instalados: `DATA/ART/CUTS/INTRO.MVE` e `OVRINTRO.MVE`. Legendas: `TEXT/<idioma>/CUTS/*.SVE`, no formato `quadro:texto`.

## The Master
Uma geração com a Gacrux, tocada em três camadas:
- A: original;
- B: −7 semitons;
- C: −12 semitons, com efeito metálico.

O volume alterna qual camada domina, com atrasos de 5 a 15 ms entre elas e reverberação curta. Detalhes em [../biblia/vozes.md](../biblia/vozes.md).

## Arte com texto desenhado (`pipeline/arte.py`)
- Rodar com `PY_AUDIO` (opção `-I` do Python): `extrair` (FRM do `MASTER.DAT` + soltos de `DATA/art` em `extraido/arte/`), `folhas`, `achar` (caixas de texto), `gerar` (lê `traducao/arte.json`, grava `traducao/arte-saida/`, fora do git, e comparações em `extraido/arte/comparar/`), `verificar`, `volta`.
- FRM: cabeçalho BE de 62 bytes; quadro = largura, altura, tamanho, desloc. x/y + pixels; paleta `COLOR.PAL` (×4); índice 0 = transparente. Ler e regravar reproduz o arquivo byte a byte.
- `arte.json`: `{arquivo, quadro, caixa [x,y,w,h], en, pt}` + opcionais `modo` (`cor` = rampas douradas/olivas, `transp`, `claro`, `escuro` com `limiar`), `fonte`, `alinhar` (`esq`/`centro`/`dir`), `altura`, `dy`. O texto original é achado pela máscara dentro da caixa, apagado com o fundo vizinho mais próximo e o PT é desenhado com fonte TrueType do Windows reduzida à altura do original, usando só cores sorteadas do texto original.
- Os soltos de alta resolução (`HR_*`) saem em `arte-saida/ART/INTRFACE/` mas se instalam em `DATA/art/intrface/`.

## Sincronia labial (`.LIP`, `pipeline/gerar_lip.py`)
- Formato (versão 2, inteiros **big-endian**): `0x00` versão=2, `0x04` 0x5800, `0x08` flags (0; vale 4 em 100 originais), `0x0C` 0, `0x10` comprimento decodificado, `0x14` nº de fonemas, `0x18` 0, `0x1C` nº de marcadores, `0x20` nome do som (8 bytes, sem nulo se tiver 8 letras), `0x28` `"VOC "` (VOC e um espaço), `0x2C` fonemas (1 byte cada, 0..0x29), depois marcadores de 8 bytes `(tipo, posição)`. Tamanho = `0x2C + fonemas + 8 × marcadores`. Fonte: https://fodev.net/files/fo2/lip.html (Fallout 2; o Fallout 1 usa o mesmo), conferida nos 1601 `.LIP` do MASTER.DAT.
- Marcadores = fonemas + 1 (sempre); o fonema i começa no marcador i e o último marcador é o fim do som. Tipo: 1 em 88%, 0 em 12%, sem efeito conhecido. Os 9 quadros da cabeça (`ART/HEADS/*GP.FRM`, ex.: 0 fechada, 4 lábios fechados, 7 e 8 mais abertas) vêm dos códigos: 0→0x00; 1→02 03 05 06 07 0C 0E; 2→13 14 15 16 1B 1C 1D 1E 1F 21 22 25 26 27 28; 3→01 04 0B; 4→17 18; 5→19 1A 23; 6→11 12 20; 7→08 0A 0F 10; 8→09 0D 24 29.
- **Unidade da posição = byte decodificado** (mono 16 bits, 22050 Hz = **44100 bytes/s**, não 88200 como diz a regra "×4" da documentação): conferido porque os trechos de código 0 caem no silêncio do áudio com 44100 (29 dB contra 67 dB) e não com 88200. Comprimento do LIP = 2 × amostras do cabeçalho do `.ACM` + 1 (1595 de 1601); em 50 `.LIP` (LIEUT*, outros) o último marcador passa do `.ACM` original, defeito dos dados originais.
- Originais: média 8,8 fonemas/s (p5 5,6; mediana 8,7; p95 12,2; máx 20,1); lacuna mediana entre marcadores ~90 ms.
- Atenção: `arte.ler_dat` devolve vazio nas entradas com atributo 0x20 (tamanho empacotado 0), caso de 879 `.ACM`; `gerar_lip.py --extrair` lê direto do DAT.
- Geração: envelope RMS de 10 ms; núcleos silábicos = picos do envelope suavizado (≥ 80 ms de distância, vale ≥ 2,5 dB); silêncio ≥ 120 ms fecha a boca. O texto da fala (`falas.json`) dá, por sílaba (grupo de vogais), a vogal (a→7, e→1, o→8, i→3, u→6) e a consoante inicial (b p m→4, f v→3, t d n l→1, s z x j→5, r g k q c→2); sílaba do texto e núcleo do áudio se casam por posição proporcional. Cada sílaba vira consoante, vogal e, se longa, quadro 2 (meia boca). Posições em bytes de `2 × amostras` do `.ACM`; o `.ACM` é lido como mono, igual ao jogo.
- Conferir: `--conferir N` grava gráficos (energia, núcleos, quadros) em `extraido/lip/conferir/`.

