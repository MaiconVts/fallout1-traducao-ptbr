# Instalação

O pacote funciona com o Fallout 1 original (Steam ou GOG), com ou sem o patch de alta resolução. Nenhum arquivo
`.DAT` do jogo é alterado. O jogo lê os arquivos soltos da pasta `DATA` antes de procurar dentro do
`MASTER.DAT`, então a tradução entra como uma camada por cima do original e pode ser retirada a qualquer momento.

## O que é instalado

| Pasta, dentro de `DATA/` | Conteúdo |
|---|---|
| `TEXT/PORTUGUESE/` | Todo o texto: diálogos, itens, interface, legendas dos vídeos, finais, citações e créditos |
| `SOUND/SPEECH/<personagem>/` | As falas dubladas (`.ACM`) e a sincronia labial (`.LIP`) de 21 personagens e do Narrador |
| `ART/CUTS/` | `INTRO.MVE` e `OVRINTRO.MVE`, os dois vídeos com fala, com a voz em português |
| `ART/INTRFACE/` | 36 telas e botões com o texto redesenhado em português |

Além da cópia, o idioma do jogo passa a ser português: no `fallout.cfg`, a linha `language=english` vira
`language=portuguese`.

## Instalação automática

1. Baixe o `fallout1-ptbr.zip` na página de [releases](https://github.com/MaiconVts/fallout1-traducao-ptbr/releases/latest)
   e descompacte em qualquer pasta. Quem clonou o repositório pode usar a pasta `pacote/` diretamente.
2. Rode o instalador:
   - **Windows:** dois cliques em `INSTALAR.bat`.
   - **Linux e macOS:** num terminal aberto na pasta, `bash instalar.sh`.
3. Abra o jogo normalmente.

### Como o instalador encontra o jogo
Uma pasta é aceita como do Fallout 1 quando tem o `MASTER.DAT` e o executável do jogo. O instalador procura em:

- a pasta onde o pacote foi descompactado e a pasta acima dela;
- **Windows:** a Steam (lida do registro) e todas as bibliotecas listadas no `libraryfolders.vdf`; o GOG
  (registro e pastas padrão, como `C:\GOG Games\Fallout`);
- **Linux:** Steam nativa, Flatpak e Snap, com as bibliotecas do `libraryfolders.vdf` (o que cobre o Proton),
  prefixos do Wine, Heroic, Lutris e o fallout1-ce;
- **macOS:** Steam, garrafas do CrossOver e a pasta Aplicativos.

Se achar mais de uma instalação, ele lista e pergunta qual usar. Se não achar nenhuma, pede o caminho. Também
dá para indicar a pasta de saída:

```
INSTALAR.bat -Jogo "D:\Jogos\Fallout"
bash instalar.sh --jogo "/caminho/para/Fallout"
```

### O que o instalador faz na pasta do jogo
1. Cria a pasta `backup-ptbr/` e guarda nela uma cópia do `fallout.cfg` e de todo arquivo do jogo que seria
   substituído. Numa instalação comum, só há um: o `HR_IFACE_800.FRM` do patch de alta resolução.
2. Copia a pasta `DATA` do pacote para a pasta `DATA` do jogo.
3. Anota cada arquivo copiado em `ptbr-instalados.txt`.
4. Troca o idioma no `fallout.cfg`. Só o valor muda: o resto do arquivo, inclusive as quebras de linha do
   Windows, fica como estava.

Rodar o instalador de novo, por exemplo com uma versão nova do pacote, é seguro: o backup do original é feito
só na primeira vez e não é sobrescrito.

No Linux e no macOS, onde maiúsculas e minúsculas fazem diferença nos nomes de pasta, o instalador respeita a
grafia que já existe no jogo: se a pasta se chama `data`, os arquivos vão para `data`, e não para uma nova `DATA`.

## Desinstalar

- **Windows:** dois cliques em `DESINSTALAR.bat`.
- **Linux e macOS:** `bash desinstalar.sh`.

O desinstalador apaga os arquivos listados em `ptbr-instalados.txt`, devolve o que estava em `backup-ptbr/`
(inclusive o `fallout.cfg`) e remove as pastas que ficaram vazias. A pasta do jogo volta a ser exatamente o
que era antes da instalação.

Trocar `language=portuguese` de volta para `language=english` no `fallout.cfg` devolve só o texto ao inglês.
As vozes, os vídeos e as telas continuam em português, porque o jogo os lê da pasta `DATA` em qualquer idioma.
Para voltar ao original por completo, use o desinstalador.

## Instalação manual

Para quem prefere não rodar script, ou quando o instalador não funcionar:

1. Encontre a pasta do jogo, a que tem o `MASTER.DAT`. Na Steam, pelo botão de engrenagem do jogo,
   *Gerenciar* → *Ver arquivos locais*.
2. Guarde uma cópia do `fallout.cfg` e, se existir, de `DATA\ART\INTRFACE\HR_IFACE_800.FRM`.
3. Copie a pasta `DATA` do pacote para dentro da pasta do jogo e aceite mesclar as pastas e substituir o arquivo
   repetido. No Linux e no macOS, se o jogo tiver a pasta com outra grafia (`data`, `Data`), copie o conteúdo
   para dentro dela.
4. Abra o `fallout.cfg` num editor de texto e, na seção `[system]`, troque `language=english` por
   `language=portuguese`. Se o arquivo não existir, abra o jogo uma vez e feche, para que ele seja criado.

Para desfazer à mão: apague `DATA/TEXT/PORTUGUESE`, as 22 pastas de personagem em `DATA/SOUND/SPEECH`
(`ARDSH`, `BUTCH`, `CABBT`, `DEKKR`, `GIZMO`, `HARLD`, `HARRY`, `JAINN`, `KILLN`, `LAURA`, `LIEUT`, `LOXLY`, `MASTR`,
`MAXSN`, `MORPH`, `NARRATOR`, `NICOL`, `OVRSR`, `RHOMB`, `SETTT`, `TANDI`, `VVREE`), os dois `.MVE` de
`DATA/ART/CUTS` e os 36 `.FRM` de `DATA/ART/INTRFACE` que vieram no pacote. Depois, devolva o
`HR_IFACE_800.FRM` e o `fallout.cfg` guardados. Antes de apagar, confira que essas pastas não têm arquivos de
outro mod.

## Problemas comuns

**O Windows avisa que protegeu o computador.** O aviso aparece para arquivos baixados da internet. Clique em
*Mais informações* → *Executar assim mesmo*. O instalador é um script de texto e pode ser lido antes:
`INSTALAR.bat` só chama o `instalar.ps1`.

**Acesso negado ao copiar.** Acontece quando o jogo está numa pasta protegida, como `Arquivos de Programas`
fora da Steam. Clique com o botão direito no `INSTALAR.bat` e escolha *Executar como administrador*.

**O instalador não achou o jogo.** Informe o caminho quando ele pedir, ou use `-Jogo` / `--jogo`. A pasta certa
é a que tem o `MASTER.DAT`.

**O jogo continua em inglês.** Confira se o `fallout.cfg` que o jogo usa é o da pasta onde a tradução foi
instalada e se a linha está como `language=portuguese`.

## Onde foi testado
O ciclo completo (instalar, instalar de novo, desinstalar) foi testado numa cópia do jogo da Steam, no Windows
11, com o patch de alta resolução: depois de desinstalar, a pasta ficou idêntica byte a byte à original. O
instalador de Linux e macOS passou pelo mesmo teste num ambiente bash do Windows, com uma parte do pacote. A
diferença de maiúsculas e minúsculas nos nomes de pasta não pode ser reproduzida no Windows; relatos de uso no
Linux e no macOS são bem-vindos nas issues.
