# Bíblia: mapa e perfil das vozes

Cada personagem tem uma voz só dele: nenhum `voiceName` se repete. Quando a voz pronta fica parecida demais com a de outro personagem, a diferença vem do pós-processamento (altura, rouquidão, efeito). A ficha de cada um está em [`dublagem/fichas.json`](../dublagem/fichas.json).

As vozes são as 30 vozes prontas do Gemini TTS, com a descrição oficial ("Gravelly", "Smooth" etc.).

## Personagens com voz

| Personagem | Onde | Voz (Gemini) | Perfil: sexo, idade, tom e ritmo | Pós-processamento | Modelo |
|---|---|---|---|---|---|
| Narrador | Abertura e finais | Algenib (Gravelly) | H, 45 a 60 anos; grave, solene, documental, cansado de ver o mundo acabar; lento e firme | — | `gemini-3.8-flash-tts` |
| Overseer | Vault 13 | Schedar (Even) | H, 50 a 60 anos; gerente cansado, contido, paternal sem jeito, gagueja quando se emociona, frio ao decidir | — | `gemini-3.8-flash-tts` |
| Aradesh | Shady Sands | Charon (Informative) | H, 50 a 60 anos; patriarca grave, pausado, desconfiado, protetor | — | `gemini-3.8-flash-tts` |
| Tandi | Shady Sands | Leda (Youthful) | M, 18 a 22 anos; enérgica, curiosa, impulsiva, ri fácil | — | `gemini-3.8-flash-tts` |
| Killian Darkwater | Junktown | Orus (Firm) | H, 40 a 50 anos; seco, honesto, durão e cansado | — | `gemini-3.8-flash-tts` |
| Gizmo | Junktown | Algieba (Smooth) | H, 45 a 55 anos, obeso; meloso, untuoso, ameaça sorrindo, respiração pesada | Um pouco mais grave (−1 semitom) | `gemini-3.8-flash-tts` |
| Harold | Andarilho ghoul | Enceladus (Breathy) | H, velho; rabugento e bem-humorado, ri de si mesmo | Rouquidão (distorção leve e corte de agudos), −1 semitom | `gemini-3.8-flash-tts` |
| Set | Necropolis | Fenrir (Excitable) | H, ghoul; arrogante, debochado, sibilante, chama todo mundo de "normie" | Rouquidão e chiado (mais áspero que o Harold) | `gemini-3.8-flash-tts` |
| Harry | Necropolis | Umbriel (Easy-going) | H, super mutante; bruto, lento, fala errado de propósito | −4 semitons, mais corpo nos graves | `gemini-3.8-flash-tts` |
| Decker | Hub | Zubenelgenubi (Casual) | H, 40 a 50 anos; chefe do crime, frio e polido, ameaça baixo e sem pressa | — | `gemini-3.8-flash-tts` |
| Butch Harris | Hub | Puck (Upbeat) | H, 40 a 50 anos; grosseiro, ranzinza, simplório, preconceituoso | — | `gemini-3.8-flash-tts` |
| Loxley | Hub | Sadaltager (Knowledgeable) | H, 40 a 50 anos; teatral, cheio de floreio, "inglês de palco" | — | `gemini-3.8-flash-tts` |
| Jain | Catedral | Kore (Firm) | M, 40 a 50 anos; anciã solene, altiva, sacerdotal | — | `gemini-3.8-flash-tts` |
| Laura | Catedral | Achernar (Soft) | M, 20 a 30 anos; doce, cautelosa, com medo de ser ouvida. **Tem falas por gênero do jogador** (`laura0m` e `laura0f`) | — | `gemini-3.8-flash-tts` |
| Morpheus | Catedral | Rasalgethi (Informative) | H, 40 a 50 anos; fanático carismático, sermão, sombrio | — | `gemini-3.8-flash-tts` |
| Nicole | Boneyard | Sulafat (Warm) | M, 30 a 40 anos; líder dos Seguidores, serena, idealista, articulada | — | `gemini-3.8-flash-tts` |
| Cabbot | Irmandade do Aço | Achird (Friendly) | H, 25 a 35 anos; guarda do portão, sério e formal, simpático por baixo | — | `gemini-3.8-flash-tts` |
| Rhombus | Irmandade do Aço | Sadachbia (Lively) | H, 35 a 45 anos; chefe dos paladinos, durão, curto e direto | −1 semitom | `gemini-3.8-flash-tts` |
| Vree | Irmandade do Aço | Erinome (Clear) | M, 35 a 45 anos; escriba-chefe, técnica, seca, didática | — | `gemini-3.8-flash-tts` |
| John Maxson | Irmandade do Aço | Alnilam (Firm) | H, 60 a 70 anos; general velho, autoritário, peso de comando | −1 semitom, voz mais "velha" | `gemini-3.8-flash-tts` |
| Lieutenant | Base Militar | Iapetus (Clear) | H, super mutante inteligente; frio, clínico, desprezo calmo | −2 semitons, mais corpo nos graves | `gemini-3.8-flash-tts` |
| The Master | Catedral (subsolo) | Gacrux (Mature) | Ser fundido de muitas pessoas e máquina; voz de comando, megalomaníaca, ora sedutora, ora furiosa | **Três camadas da mesma fala** (abaixo) | `gemini-3.8-flash-tts` |

## Modelo de cada personagem
Cada personagem foi gerado inteiro, num único pedido e num único modelo, para a voz não mudar entre as falas. Na produção final as 22 vozes saíram do `gemini-3.8-flash-tts`. O `gemini-3.8-flash-lite-tts` chegou a ser planejado para os personagens secundários, mas não foi usado, e o `gemini-3.1-flash-tts-preview` ficou de fora porque recusa pedidos longos com `SAFETY`. Refazer um personagem significa gerá-lo inteiro de novo, no mesmo modelo. O método está em [`docs/dublagem.md`](../docs/dublagem.md).

## Vozes livres (reserva)
Femininas: Zephyr (Bright), Aoede (Breezy), Callirrhoe (Easy-going), Autonoe (Bright), Despina (Smooth), Laomedeia (Upbeat), Pulcherrima (Forward), Vindemiatrix (Gentle).
Masculinas: nenhuma. As 16 vozes masculinas já estão em uso; um personagem masculino novo precisa de uma voz feminina com altura reduzida ou de uma voz já usada, transformada a ponto de não ser reconhecível.

## The Master: três vozes ao mesmo tempo
A mesma fala gerada uma vez e tocada em três camadas simultâneas, com alturas diferentes, alternando qual delas domina.
1. **Gerar uma vez** com a Gacrux. Uma voz feminina madura dá a camada humana e feminina sem transformação.
2. **Três camadas** do mesmo áudio, sincronizadas:
   - A: original (feminina, humana);
   - B: −7 semitons (masculina);
   - C: −12 semitons, com um leve efeito metálico (a máquina, o monstro).
3. **Alternar a altura:** o volume de cada camada muda ao longo da fala (por frase ou por palavra forte), para que ora domine a mulher, ora o homem, ora a máquina. As outras duas ficam por baixo, nunca mudas.
4. **Mesclar:** pequenos atrasos entre as camadas (de 5 a 15 ms) dão o efeito de coro, e uma reverberação curta põe as três no mesmo espaço.
5. **Conferir:** a fala precisa continuar inteligível; se embolar, baixar a camada C.

## Diferenciar com altura e equalização
Quando duas vozes soarem parecidas, ou quando faltar voz livre, mexer na **altura (pitch)** e na **equalização (graves, médios e agudos)**, de preferência nos personagens menos importantes. Os principais (Narrador, Overseer, Tandi, Set, Morpheus, Maxson, Lieutenant, The Master) ficam o mais perto possível da voz pura.
- **Altura:** de −3 a +2 semitons, sem mudar a velocidade da fala; fora disso, a voz começa a soar artificial.
- **Graves:** realçar dá peso e idade (chefes, mutantes); cortar deixa a voz mais leve e jovem.
- **Médios:** realçar a faixa de ~1 a 2 kHz deixa a voz nasal ou "de rádio"; cortar deixa mais macia.
- **Agudos:** realçar a faixa acima de ~6 kHz dá brilho e chiado (ghouls); cortar deixa abafada, velha ou distante.
- Registrar o ajuste de cada personagem na coluna "Pós-processamento", para usar sempre o mesmo.
- Com uma voz pronta e esses quatro ajustes, uma mesma voz do Gemini rende vários personagens menores que não soam iguais. Isso resolve a falta de vozes masculinas livres.

## Regras do mapa
- Personagem novo: escolher uma voz livre do sexo certo, registrar aqui antes de gerar e atualizar a reserva.
- Dois personagens da mesma cena (ex.: Aradesh e Tandi, Killian e Gizmo) precisam soar bem diferentes; se o teste mostrar que estão parecidos, a correção entra no pós-processamento de um deles.
- Ghouls (Harold, Set) sempre com rouquidão; super mutantes (Harry, Lieutenant) sempre mais graves. O efeito é do grupo, mas a intensidade é de cada um.
