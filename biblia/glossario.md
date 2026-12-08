# Glossário oficial da tradução (Fallout 1 PT-BR)

> **Regra de base:** a terminologia segue **exatamente a tradução oficial PT-BR da Bethesda (Fallout 4/76)**. O que a oficial traduz, traduz igual (Vault = Refúgio, Overseer = Supervisor, Deathclaw = Destroçador, Ghoul = Necrótico, Radscorpion = Escorpião Radioativo, Super Mutant = Supermutante, Caps = Tampas, Raiders = Invasores, Holotape = Holodisco, Buffout = Anabol, Wasteland = os Ermos, Power Armor = Armadura Potente...). O que ela deixa em inglês fica em inglês (Pip-Boy, Stimpak, RadAway, Brahmin, Vault-Tec, Mr. Handy...). **Nunca palavra inventada ou desconhecida.**

Como consultar a oficial: `python pipeline/termo_oficial.py "<nome exato>"` (nome exato) e `python pipeline/termo_oficial.py --contem "<palavra>" --max 10` (frases inteiras EN/PT: gênero, artigo, plural, uso). Os dados vêm da localização do Fallout 76 e ficam fora do repositório; o caminho é configurável (ver [`docs/pipeline-tecnico.md`](../docs/pipeline-tecnico.md)).

Regra para quem traduz ou revisa: **consulte este arquivo antes e siga-o à risca.** Termo que faltar: consulte a oficial pelo comando acima; se não houver, use português comum e claro, de forma consistente, e registre aqui. Em conflito, vale este glossário e depois [`docs/traducao.md`](../docs/traducao.md). As falas dubladas foram geradas a partir do texto final, portanto seguem este glossário.

Marcas: **[OFICIAL]** = forma achada na tradução oficial PT-BR (Fallout 76/4); vale exatamente. **[SEM OFICIAL]** = a oficial não tem o termo; português comum e claro escolhido por analogia. **[DUB]** = termo que aparece em fala dublada, com a mesma forma na voz. **[REGRA]** = vem das regras de tradução (`docs/traducao.md`). **[LIMITE]** = texto de interface com espaço limitado (seção 5).

Fonte do inglês: os textos originais do jogo, extraídos do `MASTER.DAT`. Nenhuma tradução anterior foi usada.

---

## 1. Nomes que NÃO se traduzem

Regra geral: **nome próprio de pessoa, cidade, região e lugar do Fallout 1 fica em inglês, a não ser que a oficial traduza** (conferido: "Lost Hills" = Colinas Perdidas; "Enclave" = Enclave; "Brotherhood of Steel" = Irmandade do Aço). Marca/produto: segue a oficial (seção 1.3).

### 1.1 Pessoas (levantadas dos arquivos `.MSG` de `DIALOG/` e do texto) [SEM OFICIAL: nomes próprios do FO1]
Principais, com voz ou presentes nas falas dubladas:
Aradesh, Tandi, Seth (capitão da guarda de Shady Sands), Razlo, Agatha, Dharma (o fundador, citado em provérbios), Ian, Killian Darkwater, Gizmo ("Giz"), Harold, Set (líder necrótico de Necropolis), Harry, Decker, Butch Harris, Loxley (Lorenzo the Munificent), Jain, Laura, Morpheus, Nicole, Cabbot, Rhombus, Vree, John Maxson, Roger Maxson, Rae.

**Atenção: `Seth` (Shady Sands, `SETH.MSG`) e `Set` (Necropolis, `SET.MSG`) são personagens diferentes. Nunca unificar a grafia.** [DUB: Aradesh diz "Seth"]

Demais (por arquivo/texto): Abel, Alan, Alex, Alya, Amber, Andrew, Avery, Barracus, Barry, Beca, Bill, Billy, Bob (Iguana Bob Frazier), Brenden, Caleb, Calder, Cally, Chak'ra Farli (Farli), Chuck, Cindy, Cleo, Cougar, Curtis, Dan, Dane, Darrel, Daren Hightower, Demetre, Diana, Dolgan, Doc Morbid, Duc, Dugan, Francis, Gabriel, Garl Death-Hand, Garret, Gary, Gideon, Gretch, Guido, Gunther, Gwen, Heather, Irwin, Izo, Jake, Jarvis, Jasmine, Jason, Jennifer, Jon (Jon Zimmerman), Julianna, Justin (Greene), Kane, Katja, Kenji, Kenny, Keri, Kyle, Lance, Larry, Lars, Lasher, Lemmy, Lenore, Leon, Leone, Lorri, Lorrian, Lorraine, Lyle, MacRae, Marcelle, Marney, Mathia, Michael, Michelle, Mike, Miles, Neal, Neil, Orfeo, Patrick, Paul, Peter, Phil, Razor, Richie, Richard Grey, Romero, Rufus, Rutger, Sally, Sammael, Sammy, Sarah, Saul, Sherry, Sid, Sinthia, Slappy, Smitty, Sophia, Talius/Talus, Taylor, Terry, Theresa, Therax, Thomas, Thorndyk, Tolya, Trent, Trish, Troy, Tycho, Tylier, Uthern, Vance, Vasquez, Victor, Vinnie, Viola, Zack, Zark, Zax.
Apelidos de gangue e afins (ficam): Cougar, Wiggum, Twitch, Scars, Hammer, Skunk, Shark, Pops, Pugsley, Boogie, Mephisto, Loki.

### 1.2 Cidades, regiões e lugares
Ficam em inglês [SEM OFICIAL: nomes próprios do FO1]: Shady Sands, Junktown, Hub (o Hub), Necropolis, Boneyard (o Boneyard), Adytum, Glow (o Glow; a oficial só traduz "Glowing" = Resplandecente, não o lugar), Great Glow, Mariposa (Mariposa Military Base), West Tek (variante "West Tech" vira West Tek), Camarillo, Bakersfield, Los Angeles / LA, Livermore, Santose, Penticton, City of Death [DUB: Tandi diz "City of Death"].
**Traduzidos pela oficial:** Vault 13 = **o Refúgio 13** ("no Refúgio 13", "do Refúgio"; Vault 15 = Refúgio 15) [OFICIAL: "Refúgio 94"]; Lost Hills = **Colinas Perdidas** [OFICIAL] ("as Colinas Perdidas").
Bairros do Hub: Downtown, Heights, Old Town, Water Merchants' district (ver 2). Estabelecimentos com nome próprio ficam: Crash House, Bob's Iguana Bits, Beth's Palace of Pleasure, All-N-One Store, Malibu Stu's, Gizmo's Casino, Merchant Market [SEM OFICIAL].
Países e lugares reais com nome consagrado se traduzem: Alasca, Canadá, China, Estados Unidos, México, Califórnia, Nevada, Texas, Colúmbia Britânica, Comunidade Europeia [DUB], Nova Califórnia [DUB].

### 1.3 Marcas, empresas e produtos
**Ficam em inglês [OFICIAL]:** Pip-Boy ("Pip-Boy 2000"), Stealth Boy, RobCo, Vault-Tec, Vault Boy, V.A.T.S., S.P.E.C.I.A.L., G.E.C.K., Nuka-Cola (e "Nuka Cola"), Stimpak, Super Stimpak, Mentats, Psycho, Jet, RadAway ("Rad-Away" vira RadAway), Rad-X, Fat Man, Mr. Handy, Brahmin, Yao Guai, Minigun.
**Ficam em inglês [SEM OFICIAL]:** FEV, Desert Eagle, Mauser, Winchester, Colt, Sig-Sauer, Rockwell, Schuler-Kapp, Red Ryder BB Gun, Wattz Electronics, Friendly Lending Company, Interplay Productions ("Interplay Productions apresenta..." [DUB]), Fallout. A forma curta "PIP" também fica ("uma foto no seu PIP" [DUB]).
**Mudam pela oficial:** Buffout = **Anabol**; Power Fist = **Punho Potente**; Holotape/Holodisk = **Holodisco**; caps = **Tampas** (seção 3.1).

### 1.4 Grupos com nome próprio (não se traduzem) [SEM OFICIAL]
Vipers, Khans, Blades, Rippers, Skulz, Regulators, Gun Runners (variantes "Gunrunners", "Gun Runner" viram **Gun Runners**), Far Go Traders (variantes viram **Far Go Traders**), Crimson Caravan, Water Merchants, Skum Pitt, Texas Rangers (referência histórica). Enclave = **o Enclave** [OFICIAL] (igual).

---

## 2. Facções, grupos e cargos

| Inglês | Português | Marca / obs. |
|---|---|---|
| Brotherhood of Steel / the Brotherhood | **Irmandade do Aço** / a Irmandade (sigla oficial "IdA", só se faltar espaço) | [OFICIAL][DUB] |
| Enclave | **o Enclave** | [OFICIAL] |
| Followers of the Apocalypse / the Followers | Seguidores do Apocalipse / os Seguidores | [SEM OFICIAL][DUB]. "Followers" solto = "seguidores" na oficial |
| Children of the Cathedral / the Children | **Prole da Catedral** / a Prole | [SEM OFICIAL], segue o padrão oficial "Children of Atom" = "Prole do Átomo". Antes "Filhos da Catedral" |
| Cathedral | **Catedral** (feminino: "a Catedral", "na Catedral") | [OFICIAL] |
| Cathedral of Happiness | Catedral da Felicidade | [SEM OFICIAL] |
| the Master | o Mestre | [SEM OFICIAL][DUB]. A oficial só usa "Mestre" em cargos ("Sargento Mestre") |
| the Unity | a Unidade | [SEM OFICIAL][DUB] |
| Overseer | **Supervisor** (feminino "Supervisora"; "o Supervisor") | [OFICIAL]. O Overseer do FO1 é homem: "o Supervisor". Antes "Overseer" |
| Vault Dweller / Vault Dwellers | **Habitante do Refúgio** / Habitantes do Refúgio (neutro: "habitante") | [OFICIAL] |
| Raiders / raiders | **Invasores** (invasor/invasora; só "Invasores" em maiúscula quando for nome de grupo) | [OFICIAL]. Antes "saqueadores" |
| Desert Raiders | Invasores do Deserto | [OFICIAL: Raiders = Invasores; "do Deserto" = comum] |
| Scavs (Adytum), scavenger | Saqueadores (os Scavs de Adytum), saqueador | [OFICIAL: scavenger = Saqueador]. Cuidado para não confundir com Raiders = Invasores |
| carrion feeders / carrion eaters | comedores de carniça | [SEM OFICIAL][DUB] |
| Thieves' Guild / Circle of Thieves | Guilda dos Ladrões / Círculo dos Ladrões | [SEM OFICIAL] |
| Elder / High Elder (Irmandade) | **Ancião** / Alto Ancião ("Ancião John Maxson") | [OFICIAL: "Ancião Roger Maxson"]; Alto Ancião [SEM OFICIAL]. Antes "Elder" em inglês. Ancião(ã) de outras comunidades (Jain): igual |
| Paladin | **Paladino** | [OFICIAL] |
| Head Paladin | Paladino-Chefe | [SEM OFICIAL]. A oficial tem "Comandante-Paladino" (Paladin-Commander), cargo diferente |
| Scribe / Senior Scribe | **Escriba** / **Escriba Sênior** | [OFICIAL] |
| Head Scribe / Master Scribe / Initiate Scribe | Escriba-Chefe / Mestre Escriba / Escriba Iniciante | [SEM OFICIAL] |
| Knight | **Cavaleiro** | [OFICIAL]. Head Knight = Cavaleiro-Chefe [SEM OFICIAL] |
| Initiate | **Iniciante** | [OFICIAL] |
| Father (Morpheus, Lasher, Pinochet) | Padre | [SEM OFICIAL] |
| Brother / Sister | Irmão / Irmã | [SEM OFICIAL] |
| High Priest / High Priestess / Holy One | Sumo Sacerdote / Suma Sacerdotisa / o Santo | [SEM OFICIAL] |
| Sheriff | **Xerife** | [OFICIAL] |
| Deputy | **Agente** | [OFICIAL] (oficial traduz Deputy por "Agente") |
| Mayor | **Prefeito** (Prefeita) | [OFICIAL] |
| Lieutenant | **Tenente** ("o Tenente do Mestre"; "Mutant Lieutenant" = Tenente mutante) | [OFICIAL]; nome de arquivo/voz continua "Lieutenant" |
| Captain / Sergeant / General / Commander | Capitão / Sargento / General / Comandante | [OFICIAL] |
| Soldier / Scientist / Merchant / Trader | Soldado / Cientista / Comerciante / Comerciante | [OFICIAL] |
| Settler(s) | Colono(s) | [OFICIAL] |
| Cultist | Cultista | [OFICIAL] |
| Mr. / Mrs. / Doc / Doctor | Sr. / Sra. / Doc / Doutor (Doctor-cargo: Médico) | [SEM OFICIAL] |
| Don (Don Gizmo) | Don | [SEM OFICIAL][DUB] |
| Normals / Prime Normals | Normais / Normais Primários | [SEM OFICIAL] |
| Nightkin | Nightkin (Nightkin Pensador) | [SEM OFICIAL]: a oficial não tem |
| Chosen Ones | Escolhidos | [SEM OFICIAL] |
| Servitor | Servitor | [SEM OFICIAL] |
| Wasteland dweller / Wastelander | **Habitante dos Ermos** | [OFICIAL] |
| Wanderer / traveler | **viajante** | [OFICIAL: "Viajante"][DUB: Aradesh] |
| Tribal | Tribal | [OFICIAL] |

---

## 3. Termos do jogo

### 3.1 Mundo e história
| Inglês | Português | Marca / obs. |
|---|---|---|
| Vault | **Refúgio**, **masculino**: "o Refúgio", "no Refúgio 13", "um Refúgio", plural "os Refúgios". Em fala dublada: "Refúgio Treze" (por extenso). "Vault-Tec" fica | [OFICIAL] ("Refúgio 94", "preso em algum lugar no Refúgio") |
| Vault 13 (escrito) | **Refúgio 13** | [OFICIAL]. Texto sem voz mantém o numeral |
| wasteland | **os Ermos** (plural, masculino: "nos Ermos", "dos Ermos", "pelos Ermos"). Nunca "terra devastada" nem "o Ermo" | [OFICIAL] ("Sobrevivência nos Ermos") |
| the Great War | a **Grande Guerra** | [OFICIAL] |
| the Hub / Boneyard | o Hub / o Boneyard (masculino) | [SEM OFICIAL][DUB] |
| Junktown / Shady Sands / Necropolis / Adytum | sem artigo ("em Junktown") | [SEM OFICIAL][DUB] |
| New California / NCR | Nova Califórnia / Nova República da Califórnia | [SEM OFICIAL][DUB] |
| Steel Plague | Praga de Aço | [SEM OFICIAL][DUB] |
| Dark Age(s) | Idade das Trevas | [SEM OFICIAL][DUB] |
| Citadel (da Irmandade) | Cidadela | [SEM OFICIAL][DUB] |
| Mutant Stronghold | Fortaleza Mutante | [SEM OFICIAL][DUB] |
| Military Base / Research Facility | Base Militar / Instalação de Pesquisa ("Complexo de Pesquisas" na oficial: **usar Complexo de Pesquisas**) | Research Facility [OFICIAL: "Complexo de Pesquisas do Enclave"]; Military Base [SEM OFICIAL] |
| Vats (tanques de FEV) | os Tanques (do Mestre); "tanques" comum | [SEM OFICIAL][DUB] |
| FEV | FEV; por extenso "Vírus de Evolução Forçada" | [SEM OFICIAL] |
| Holy Flame / Sacred Fire | a Chama Sagrada | [SEM OFICIAL] |
| Dark God | o Deus Sombrio | [SEM OFICIAL] |
| Nexus of Rebirth | o Nexo do Renascimento | [SEM OFICIAL] |
| Water Tower | a Torre d'Água | [SEM OFICIAL][DUB: "bomba d'água"] |
| Hub Script / Hub Bucks / bucks | Hub Script / Hub Bucks (nomes de moeda local, mantidos); "bucks" genérico = "pratas" | [SEM OFICIAL][DUB] |
| bottle caps / caps | **Tampas** (feminino: "100 Tampas", "as Tampas"); uma só = "tampa"; item "Tampa de garrafa" | [OFICIAL] |
| Gardens (Shady Sands) | as Hortas | [SEM OFICIAL][DUB] |
| Brahmin Pens | os Currais de Brahmin | [OFICIAL: Brahmin] |
| Guard House | o Posto da Guarda | [SEM OFICIAL][DUB] |
| Weapon Shop / General Store | Loja de Armas / Loja Geral | [SEM OFICIAL] |
| Town Hall | Prefeitura | [SEM OFICIAL] |

### 3.2 Criaturas e seres
| Inglês | Português | Marca / obs. |
|---|---|---|
| ghoul | **Necrótico** (masculino: "os Necróticos", "o Necrótico", "a Necrótica"; minúsculo em fala corrente: "os necróticos") | [OFICIAL] ("Necrótico Feroz") |
| super mutant | **Supermutante** (uma palavra; plural "Supermutantes") | [OFICIAL] |
| mutant | mutante | [OFICIAL] |
| mutie (gíria) | "mutante" com tom de desprezo | [SEM OFICIAL] |
| Mutant Hound | **Cão Mutante** | [OFICIAL] |
| radscorpion / Rad Scorpion | **Escorpião Radioativo** (masculino; plural "Escorpiões Radioativos") | [OFICIAL] |
| brahmin | **Brahmin** (invariável: "o/a Brahmin", "os Brahmin") | [OFICIAL] |
| Death Claw / Deathclaw | **Destroçador** (masculino; plural "Destroçadores") | [OFICIAL] ("Ovo de Destroçador") |
| Floater | **Flutuador** | [OFICIAL] |
| Centaur | Centauro | [SEM OFICIAL] |
| mole rat | **Rato-Toupeira** (com hífen) | [OFICIAL] |
| pig rat / rat | pig rat (mantém) / rato | [SEM OFICIAL] |
| radroach | **Barata Radioativa** | [OFICIAL] |
| bloatfly | **Varejeira-Gigante** | [OFICIAL] |
| Giant Ant / Gecko | formiga gigante / lagarto-gecko (gecko) | [SEM OFICIAL] |
| Dog / Wolf | cão (ou cachorro) / **Lobo** | [OFICIAL] |
| Robot / Robobrain | **Robô** / **Robomente** | [OFICIAL] |
| Mr. Handy | Mr. Handy | [OFICIAL] |
| Yao Guai | Yao Guai | [OFICIAL] |
| wanderer ghoul (Harold) | "necrótico viajante" quando preciso | [OFICIAL] |

### 3.3 Itens, drogas e equipamento (`PRO_ITEM.MSG`)
Calibre e sigla de munição ficam em inglês (10mm JHP, 10mm AP, .44 Magnum JHP, .223 FMJ, 5mm JHP, 5mm AP, 14mm AP, Rocket AP, 12 ga.) [SEM OFICIAL].

| Inglês | Português | Marca |
|---|---|---|
| Water Chip | chip de água [DUB: Overseer também "chip controlador", "chip substituto"] | [SEM OFICIAL] |
| Power Armor / Powered Armor | **Armadura Potente** (feminino) | [OFICIAL] |
| Leather / Metal / Combat Armor | **Armadura de Couro / de Metal / de Combate** | [OFICIAL] |
| Hardened Power Armor / Tesla Armor / Brotherhood Armor | Armadura Potente Reforçada / Armadura Tesla / Armadura da Irmandade | [SEM OFICIAL] |
| Knife / Combat Knife / Throwing Knife | **Faca / Faca de Combate / Faca de Arremesso** | [OFICIAL] |
| Sledgehammer / Super Sledge | **Marreta / Super Marreta** | [OFICIAL] |
| Spear | **Lança** | [OFICIAL] |
| Crowbar | **Pé de Cabra** | [OFICIAL] |
| Rock | **Pedra** | [OFICIAL] |
| Power Fist | **Punho Potente** | [OFICIAL] |
| Club / Brass Knuckles / Spiked Knuckles | Clava / Soco-Inglês / Soco-Inglês com Espinhos | [SEM OFICIAL] |
| Pistol / 10mm Pistol / Laser Pistol / Plasma Pistol | **Pistola / Pistola 10mm / Pistola Laser / Pistola de Plasma** (14mm = Pistola 14mm [SEM OFICIAL]) | [OFICIAL] |
| SMG / 10mm SMG | **Submetralhadora / Submetralhadora 10mm** | [OFICIAL] |
| Rifle (todos) | **Fuzil**: Hunting Rifle = **Fuzil de Caça**; Assault Rifle = **Fuzil de Assalto**; Sniper Rifle = **Fuzil de Precisão**; Laser Rifle = **Fuzil Laser**; Plasma Rifle = Fuzil de Plasma [SEM OFICIAL, por analogia] | [OFICIAL] (nunca "Rifle") |
| Shotgun / Combat Shotgun | **Escopeta / Escopeta de Combate** (nunca "Espingarda") | [OFICIAL] |
| shotgun shells | **Cartuchos de Escopeta** (Calibre 12) | [OFICIAL] |
| Flamer / Flamethrower | **Lança-Chamas** (Flamethrower Fuel = Combustível de Lança-Chamas [SEM OFICIAL]) | [OFICIAL] |
| Minigun / Gatling Laser | **Minigun / Laser Gatling** | [OFICIAL] |
| Missile Launcher | **Lança-Mísseis** | [OFICIAL] |
| Rocket Launcher | Lança-Foguetes | [SEM OFICIAL] |
| Rocket / Missile | **Foguete / Míssil** (Explosive Rocket = Foguete Explosivo [SEM OFICIAL]) | [OFICIAL] |
| Grenade (Frag / Plasma / Pulse) | **Granada de Fragmentação / de Plasma / de Pulso** | [OFICIAL] |
| Molotov Cocktail / Dynamite | **Coquetel Molotov / Dinamite** | [OFICIAL] |
| Plastic Explosives | Explosivo Plástico ("Explosivos" na oficial) | [SEM OFICIAL] |
| Cattle Prod | Bastão Elétrico para Gado | [SEM OFICIAL] |
| Energy Cell / Fusion Cell | **Célula de Energia / Célula de Fusão** | [OFICIAL] |
| Small Energy Cell / Micro Fusion Cell | Célula de Energia Pequena / Célula de Microfusão | [SEM OFICIAL] |
| Plasma Cartridge | **Cartucho de Plasma** | [OFICIAL] |
| ammo | **munição** | [OFICIAL] |
| Stimpak, Super Stimpak, Mentats, Psycho, Jet, RadAway, Rad-X, Nuka-Cola | iguais | [OFICIAL] |
| Buffout | **Anabol** | [OFICIAL] |
| chem(s) | **Narcos** (nome oficial de "chems"; "Dependente de Narcos", "Resistente a Narcos") | [OFICIAL] |
| First Aid Kit / Antidote | Kit de Primeiros Socorros [SEM OFICIAL] / **Antídoto** [OFICIAL] | |
| Doctor's Bag | **Bolsa de Médico** | [OFICIAL] |
| Geiger Counter / Motion Sensor | Contador Geiger / Sensor de Movimento | [SEM OFICIAL] |
| Stealth Boy | Stealth Boy | [OFICIAL] |
| Lock Picks / Electronic Lock Pick | Gazuas / Gazua Eletrônica (a oficial só tem "Grampo de Cabelo" para Bobby Pin) | [SEM OFICIAL] |
| Flare | **Cápsula Sinalizadora** | [OFICIAL] |
| Dog Tags | **Plaquetas** | [OFICIAL] |
| Bug (item) | Escuta | [SEM OFICIAL] |
| Tape / Tape Recorder | Fita / Gravador de Fita | [SEM OFICIAL] |
| Pass Key / Access Card / Security Card | Chave de Acesso (Vermelha/Azul/Amarela) / Cartão de Acesso / Cartão de Segurança | [SEM OFICIAL] |
| FEV Disk / Security Disk / Experiment Disk | Disco de FEV / Disco de Segurança / Disco de Experimento | [SEM OFICIAL] |
| Holotape / Holodisk | **Holodisco** (Holotape Player = Leitor de Holodisco) | [OFICIAL] |
| Water Flask / Canteen | Cantil de Água [SEM OFICIAL] / **Cantil** [OFICIAL] | |
| Iguana-on-a-stick | **Iguana no Espeto** | [OFICIAL] |
| Scorpion Tail / Radscorpion (item) | Cauda de Escorpião / Cauda de Escorpião Radioativo | [SEM OFICIAL] |
| Fridge | **Refrigerador** | [OFICIAL] |
| Locker / Footlocker | **Armário** | [OFICIAL] |
| Bookcase / Desk | **Estante de Livros** / **Mesa** | [OFICIAL] |
| Ice Chest / Bag / Briefcase | Caixa de Gelo / Saco / Maleta | [SEM OFICIAL] |
| Backpack | **Mochila** | [OFICIAL] |
| Beer / Whiskey | **Cerveja / Uísque** | [OFICIAL] |
| Booze | Bebida | [SEM OFICIAL] |
| Water / Purified / Dirty Water | **Água / Água purificada / Água suja** | [OFICIAL] |

---

## 4. Regras do jogo e interface

### 4.1 Atributos SPECIAL (`STAT.MSG`, `INVENTRY.MSG` 0-6, `SKILL.MSG` 300-317)
| Inglês | Português | Sigla [LIMITE] | Marca |
|---|---|---|---|
| Strength | **Força** | FOR | [OFICIAL] |
| Perception | **Percepção** | PER | [OFICIAL] |
| Endurance | **Resistência** | RES | [OFICIAL] |
| Charisma | **Carisma** | CAR | [OFICIAL] (a oficial usa "CAR 9+") |
| Intelligence | **Inteligência** | INT | [OFICIAL] |
| Agility | **Agilidade** | AGI | [OFICIAL] |
| Luck | **Sorte** | SOR | [OFICIAL] |
| SPECIAL | S.P.E.C.I.A.L. | | [OFICIAL] |
Siglas de 3 letras: só CAR confirmada na oficial; as outras [SEM OFICIAL]. O jogo usa 2 letras (ST, PE...) em `INVENTRY.MSG` 0-6; se estourar no jogo, cair para FO, PE, RE, CA, IN, AG, SO. Nas fórmulas de perícia usar as mesmas siglas.

Níveis (`STAT.MSG` 301-310): Péssimo, Ruim, Fraco, Razoável, Médio, Bom, Muito Bom, Ótimo, Excelente, Heroico. Versão curta de `EDITOR.MSG` 200-209 [LIMITE]: M.Ruim, Ruim, Fraco, Razoáv, Médio, Bom, M.Bom, Ótimo, Excel, Heroi [SEM OFICIAL].

### 4.2 Estatísticas derivadas e combate
| Inglês | Português | Marca |
|---|---|---|
| Health | **Saúde** | [OFICIAL] |
| Hit Points (HP) | Pontos de Vida (PV) | [SEM OFICIAL] (a oficial só tem "Saúde") |
| Action Points (AP) | **Pontos de Ação** (PA) | [OFICIAL] |
| Carry Weight | **Capacidade de Carga** | [OFICIAL] |
| Damage Resistance | **Resistência a Dano** | [OFICIAL] |
| Radiation Resistance | **Resistência à Radiação** | [OFICIAL] |
| Poison Resistance | **Resistência a Veneno** | [OFICIAL] |
| Energy Resistance (Laser/Plasma/Elétrico) | **Resistência à Energia** | [OFICIAL] |
| Level / Experience / XP | **Nível / Experiência / XP** | [OFICIAL] |
| Reputation / Karma | **Reputação / Karma** | [OFICIAL] |
| Radiation / rads | **Radiação** / rads | [OFICIAL] |
| radiation sickness | **envenenamento por radiação** | [OFICIAL] |
| Poisoned | **Envenenado** | [OFICIAL] |
| Irradiated | **Radioativo(a)** (oficial; no estado do personagem preferir "Contaminado por radiação" só se faltar espaço) | [OFICIAL] |
| Critical hit | **acerto crítico** (Critical Chance = Chance de Acerto Crítico; Better Criticals = Melhores Acertos Críticos) | [OFICIAL] |
| Damage / Radiation Damage | **Dano / Dano por Radiação** | [OFICIAL] |
| Weight / Ammo | **Peso / Munição** | [OFICIAL] |
| Cripple | **Aleijar** (verbo); estado: Braço/Perna Inutilizado(a) [SEM OFICIAL] | misto |
| Hit / Miss (combate) | **Acerto** / Erro ("Senhorita" na oficial é a moça, não o erro: usar "errou") | Hit [OFICIAL]; Miss [SEM OFICIAL] |
| Armor Class (AC) | Classe de Armadura (CA) | [SEM OFICIAL] |
| Sequence | Sequência | [SEM OFICIAL] |
| Healing Rate | Taxa de Cura | [SEM OFICIAL] |
| Damage Threshold | Limiar de Dano (Laser/Fogo/Plasma/Elétrico/EMP/Explosão) | [SEM OFICIAL] |
| Skill Points | Pontos de Perícia | [SEM OFICIAL] |
| HtH / melee | **corpo a corpo** | [OFICIAL] |
| Unarmed / Melee Damage | Dano Desarmado / Dano Corpo a Corpo | [SEM OFICIAL] |
| knocked out / down / blinded / on fire | nocauteado / derrubado / cegado / em chamas | [SEM OFICIAL]. `COMBAT.MSG` 200-422 são pedaços de frase montados no jogo ("ele" em 300, "ela" em 400): manter ordem e tempo verbal |
| Head / Eyes / Torso | **Cabeça / Olhos / Torso** | [OFICIAL] |
| Left/Right Arm, Left/Right Leg | **Braço Esquerdo/Direito, Perna Esquerda/Direita** | [OFICIAL] |
| Groin | Virilha | [SEM OFICIAL] |
| Fire / Laser / Plasma / Explosive / Poison | **Fogo / Laser / Plasma / Explosivo / Veneno** | [OFICIAL] |
| EMP | **PEM** | [OFICIAL] |
| Electrical / Explosion | Elétrico / Explosão | [SEM OFICIAL] |

### 4.3 Perícias (`SKILL.MSG` 100-117, `SKILLDEX.MSG`)
| Inglês | Português | Marca / base oficial |
|---|---|---|
| Small Guns | **Armas Pequenas** | [OFICIAL] (Bonequinho: Armas Pequenas) |
| Big Guns | **Armas Pesadas** | [OFICIAL] (Bonequinho: Armas Pesadas) |
| Energy Weapons | **Armas de Energia** | [OFICIAL] |
| Unarmed | **Desarmado** | [OFICIAL] |
| Melee Weapons | **Armas Brancas** | [OFICIAL] ("ARMAS BRANCAS"; "ataques com armas brancas") |
| Throwing | **Arremesso** | [OFICIAL] |
| First Aid | **Primeiros Socorros** | [OFICIAL] |
| Doctor | **Médico** | [OFICIAL] |
| Sneak | **Furtividade** | [OFICIAL] (Bonequinho: Furtivo) |
| Lockpick | **Arrombamento** | [OFICIAL] ("Bonequinho Arrombamento") |
| Steal | **Roubar** | [OFICIAL] |
| Traps | **Armadilhas** | [OFICIAL] |
| Science | **Ciência** | [OFICIAL] |
| Repair | **Consertar** | [OFICIAL] |
| Barter | **Negociação** | [OFICIAL] |
| Outdoorsman | **Natureba** | [OFICIAL] (nome de vantagem oficial; é o único achado) |
| Speech | Oratória | [SEM OFICIAL] (a oficial só traduz "speech" como "discurso") |
| Gambling | Apostas | [SEM OFICIAL] (a oficial usa "apostas" e "jogo") |
Botões da Skilldex (maiúsculas) [LIMITE]: SNEAK=FURTIVIDADE, LOCKPICK=ARROMBAMENTO, STEAL=ROUBAR, TRAPS=ARMADILHAS, FIRST AID=PRIM. SOCORROS, DOCTOR=MÉDICO, SCIENCE=CIÊNCIA, REPAIR=CONSERTAR [OFICIAL; abreviar só se estourar].

### 4.4 Traços (`TRAIT.MSG` 100-115)
Bruiser = **Bruiser** [OFICIAL]; Bloody Mess = **Caos Sangrento** [OFICIAL]; Night Person = **Notívago** [OFICIAL]; Chem Resistant = **Resistente a Narcos** [OFICIAL]; Chem Reliant = Dependente de Narcos [SEM OFICIAL, por analogia]; Fast Metabolism = Metabolismo Acelerado; Small Frame = Compleição Pequena; One Hander = Mão Dominante; Finesse = Sutileza; Kamikaze = Kamikaze; Heavy Handed = Mão Pesada; Fast Shot = Tiro Rápido; Jinxed = Azarado; Good Natured = Bom Coração; Skilled = Habilidoso; Gifted = Superdotado [todos SEM OFICIAL].
Traits = Traços; Tag Skills = Perícias Marcadas; Optional Traits = Traços Opcionais; Tag! = Marcar! [SEM OFICIAL].

### 4.5 Vantagens / Perks (`PERK.MSG` 101-164)
"Perk(s)" = **Vantagem(ns)** [OFICIAL]. Ficam em inglês as marcas dentro de vantagem (Nuka-Cola, Mentats, Psycho, RadAway) [OFICIAL]; Buffout vira Anabol.
**[OFICIAL]:** Night Vision = Visão Noturna; Silent Running = Corrida Silenciosa; Fortune Finder = Descobridor de Fortunas; Better Criticals = Melhores Acertos Críticos; Sharpshooter = Atirador de Elite; Sniper = Franco-atirador; Survivalist = Sobrevivente; Action Boy = Homem de Ação; Lifegiver = Vitalidade; Strong Back = Casca-Grossa; Scrounger = Parasita; Explorer = Explorador; Animal Friend = Amigo dos Animais; Mysterious Stranger = Estranho Misterioso; Ranger = Vigia; Ghost = Fantasma; Slayer = Slayer; Cannibal = Canibal; Magnetic Personality = Personalidade Magnética; Gunslinger = Pistoleiro; Rad Resistance = Resistência à Radiação; Pickpocket = Bater Carteira; Medic = Médico; Power Armor/Powered Armor = Armadura Potente; Combat Armor = Armadura de Combate; Bloody Mess = Caos Sangrento; Commando = Comando; Salesman = Vendedor.
**[SEM OFICIAL]:** Awareness = Atento (a oficial usa "Percepção", que é atributo); Bonus HtH Attacks = Ataques Corpo a Corpo Extras; Bonus HtH Damage = Dano Corpo a Corpo Extra; Bonus Move = Movimento Extra; Bonus Ranged Damage = Dano à Distância Extra; Bonus Rate of Fire = Cadência de Tiro Extra; Earlier Sequence = Sequência Antecipada; Faster Healing = Cura Acelerada; More Criticals = Mais Críticos; Presence = Presença; Toughness = Robustez; Educated = Instruído; Healer = Curandeiro; Empathy = Empatia; Silent Death = Morte Silenciosa; Mental Block = Bloqueio Mental; Dodger = Esquivo; Snakeater = Comedor de Cobras; Mr. Fixit = Conserta-Tudo; Master Thief = Mestre dos Ladrões; Master Trader = Mestre Negociador; Speaker = Orador (a oficial "Alto-Falante" é aparelho, não vantagem); Heave Ho! = Arremesso Potente!; Friendly Foe = Mira Amiga; Cult of Personality = Culto à Personalidade; Flower Child = Alma Hippie; Pathfinder = Desbravador; Scout = Batedor; Quick Pockets = Bolsos Rápidos; Smooth Talker = Bom de Papo; Swift Learner = Aprendiz Veloz; Mutate! = Mutar!; Adrenaline Rush = Descarga de Adrenalina; Nuka-Cola/Buffout/Mentats/Psycho/Radaway Craving = Vício em Nuka-Cola/Anabol/Mentats/Psycho/RadAway (**"Vício em"** é [OFICIAL]: "Vício em Mentats", "Vício em Anabol"); Weapon Long Range = Arma de Longo Alcance; Weapon Accurate = Arma Precisa; Weapon Penetrate = Arma Perfurante; Weapon Knockback = Arma de Repulsão.
Nomes de perk e traço são sem gênero para o jogador (evitar "Menino", "Garoto").

### 4.6 Interface geral [LIMITE]
Escrever em maiúsculas onde o inglês estiver em maiúsculas (botões).
**[OFICIAL]:** EXIT = SAIR; CANCEL = CANCELAR; YES/NO = SIM/NÃO; DONE = PRONTO; BACK = VOLTAR; STATUS = STATUS; AGE = IDADE; SEX = SEXO; NAME = NOME; MALE/FEMALE = HOMEM/MULHER; INVENTORY = INVENTÁRIO; MAP = MAPA; ALARM CLOCK = DESPERTADOR; ARCHIVES = ARQUIVOS; DATA = DADOS; DEFAULT = PADRÃO; DIFFICULTY = DIFICULDADE; Easy/Hard/Normal = Fácil/Difícil/Normal; Slow = Lento; VIOLENCE = VIOLÊNCIA; PERKS = VANTAGENS; LEVEL = NÍVEL; ITEMS = ITENS; USE = USAR; TAKE = PEGAR; TRADE/BARTER = NEGOCIAR; KARMA = KARMA; WEAPONS = ARMAS; ARMOR = ARMADURA; On = LIGADO ("LIG."/"DESL." para abreviar).
**[SEM OFICIAL]:** NEW GAME = NOVO JOGO; LOAD GAME = CARREGAR JOGO; SAVE GAME = SALVAR JOGO; CREDITS = CRÉDITOS; INTRO = INTRO; PREFERENCES = PREFERÊNCIAS; EXIT GAME = SAIR DO JOGO; OPTIONS = OPÇÕES; PRINT = IMPRIMIR; ERASE = APAGAR; MORE = MAIS; KILLS = MORTES; TRAITS = TRAÇOS; SKILLS = PERÍCIAS; CHAR POINTS = PONTOS; SKILL POINTS = PONTOS DE PERÍCIA; MOVE ITEMS = MOVER ITENS; SET TIMER = AJUSTAR TEMPORIZADOR; AUTOMAPS = AUTOMAPAS; CLUES = PISTAS; VIDEO ARCHIVES = ARQUIVOS DE VÍDEO; SNEAK (barra) = FURTIVO; CHEM = NARCO (oficial "Narcos").
Opções [SEM OFICIAL]: GAME DIFFICULTY = DIFICULDADE DO JOGO; COMBAT DIFFICULTY = DIFICULDADE DO COMBATE; VIOLENCE LEVEL = NÍVEL DE VIOLÊNCIA; TARGET HIGHLIGHT = DESTAQUE DO ALVO; COMBAT MESSAGES = MENSAGENS DE COMBATE; COMBAT TAUNTS = PROVOCAÇÕES; LANGUAGE FILTER = FILTRO DE LINGUAGEM; RUNNING = CORRIDA; SUBTITLES = LEGENDAS; ITEM HIGHLIGHT = DESTAQUE DE ITENS; COMBAT SPEED = VELOCIDADE DO COMBATE; TEXT DELAY = TEMPO DO TEXTO; MASTER AUDIO VOLUME = VOLUME GERAL; MUSIC/MOVIE VOLUME = VOLUME DE MÚSICA/VÍDEO; SOUND EFFECTS VOLUME = VOLUME DOS EFEITOS; SPEECH VOLUME = VOLUME DAS VOZES; BRIGHTNESS LEVEL = BRILHO; MOUSE SENSITIVITY = SENSIBILIDADE DO MOUSE; PAUSED = PAUSADO.
Valores [SEM OFICIAL]: Off = Desligado; Wimpy/Normal/Rough = Suave/Normal/Pesado; Verbose/Brief = Detalhado/Breve; Faster/Fastest = Rápido/Mais Rápido; Quiet/Loud = Baixo/Alto; None/Minimal/Normal/Maximum Blood = Nenhum/Mínimo/Normal/Sangue Máximo.
Pip-Boy: "Welcome to the Rob Co Pipboy 2000." = "Boas-vindas ao RobCo Pip-Boy 2000." [OFICIAL: "Pip-Boy 2000", "Boas-vindas"] (neutro). Mensagens de máquina: tom frio e técnico.
Meses (`EDITOR.MSG` 500-511 e `LSGAME.MSG` 117-128 abreviados): Janeiro...Dezembro; JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ [SEM OFICIAL].

---

## 5. Limites de espaço (para o validador)

### 5.1 Onde há limite [LIMITE]
Textos de interface e botões não quebram linha e têm largura fixa. Arquivos e faixas críticos:
- `GAME/EDITOR.MSG`: 100-158 (botões e títulos), 200-209 (níveis curtos), 300-318 (rótulos de estatística), 624-653 (ficha impressa, colunas alinhadas, **comprimento exato**).
- `GAME/OPTIONS.MSG`: tudo. `GAME/MISC.MSG` 10-13 (menu principal). `GAME/SKILLDEX.MSG`, `GAME/DBOX.MSG`, `GAME/LSGAME.MSG` 100-137, `GAME/INTRFACE.MSG`, `GAME/INVENTRY.MSG` 0-29, `GAME/PIPBOY.MSG` 200-215, 300-314, 600-608, `GAME/STAT.MSG` 100-137, 301-310 e 400-404, `GAME/SKILL.MSG` 100-117, `GAME/TRAIT.MSG`/`PERK.MSG` nomes (100-115 / 101-164).
- Regra provisória: nesses textos, tamanho em português **no máximo o do inglês + 3 caracteres** (botões: +1). Estourou: abreviar com ponto (Prim. Socorros). A forma oficial vem primeiro; só abrevia se estourar. O validador afina o limite medindo no jogo.
- Descrições longas (`SKILL.MSG` 200-217, `STAT.MSG` 200-237, `TRAIT.MSG` 200-215, `PERK.MSG` 201+): até 20% acima do inglês.

### 5.2 Onde não há limite
Todo `DIALOG/*.MSG` (falas): sem limite além do bom senso. Não quebrar linha dentro da fala [REGRA].

---

## 6. Tom dos personagens

Registro geral: português do Brasil falado e natural. Marcas de gagueira e ênfase seguem o padrão da dublagem: "E-eu", "V-você", "com-pu-ta-dor", "Só-me-dá-o-chip!", "che-ia" [DUB].

### 6.1 Com voz (perfil em `biblia/vozes.md`)
| Personagem | Tom em PT-BR |
|---|---|
| Narrador | Grave, solene, documental, lento. Frases curtas e secas ("Guerra. A guerra nunca muda."). Fala por extenso: "Refúgio Treze", "dois mil e setenta e sete". Direto com o jogador na 2a pessoa neutra: "Você é levado embora". Preferir **"o seu / a sua"** em texto novo |
| Overseer (o Supervisor) | Gerente cansado, contido, paternal sem jeito. Frases de burocrata ("Resumindo:", "Estimamos que..."), gagueira quando se emociona ("E-eu", "V-você"), frio ao decidir. Chama a si de "nós/a gerência". "Se cuida, tá bom?" Fala o Refúgio como "o nosso Refúgio". Imita linguagem simplória quando é irônico ("Existe um lugar ruim, de onde vêm os mutantes ruins. Ele é ruim. Refúgio é bom.") |
| Aradesh | Patriarca grave, pausado, formal e desconfiado. "Saudações, viajante." "Hmm, sim, sim, sim." Cita **Dharma** em provérbio curto entre aspas. Sem gíria. Ameaça velada, mais baixa |
| Tandi | Jovem (18-22), enérgica, curiosa, impulsiva, ri fácil. Gíria leve: "Nossa!", "tá", "gente", "Ugh!", "Ah, droga". Chama o pai de "meu pai". Falas por gênero do jogador (`_F`/`_M`): cada uma no seu gênero ("moço" em `_M`) |
| Killian Darkwater | Seco, honesto, durão e cansado. Frases curtas, sem floreio. Gíria de fronteira |
| Gizmo | Meloso, untuoso, ameaça sorrindo, respiração pesada. "Meu amigo", diminutivos, falso carinho; a ameaça vem no fim da frase |
| Harold | Velho necrótico, rabugento e bem-humorado, ri de si mesmo. Tosse e pausas [Cough]/[wheez] viram direção de estilo, não texto |
| Set | Necrótico arrogante, debochado, sibilante. Chama todo humano de "normie" (mantido) |
| Harry | Supermutante bruto, lento, **fala errada de propósito**: sem artigo, infinitivo, sem plural ("Você não parecer necrótico"). Nunca corrigir |
| Decker | Chefe do crime, frio e polido, ameaça baixo e sem pressa. Português correto e formal, sem gíria |
| Butch Harris | Grosseiro, ranzinza, simplório, preconceituoso. Gíria pesada, palavrão com a mesma força do original |
| Loxley | Teatral, floreado, "inglês de palco": em PT, linguagem empolada, arcaizante, exclamações grandiosas |
| Jain | Anciã solene, altiva, sacerdotal. Frases rituais, "Santíssimo", "Chama Sagrada" |
| Laura | Doce, cautelosa, com medo de ser ouvida. Frases hesitantes, voz baixa. Falas por gênero (`laura0m`/`laura0f`) |
| Morpheus | Fanático carismático, sermão, sombrio. Retórica de pregador: "Filhos...", repetição, "Deus Sombrio" |
| Nicole | Líder dos Seguidores: serena, idealista, articulada. Frases longas e claras |
| Cabbot | Guarda do portão: sério, formal, simpático por baixo. Linguagem militar cortês |
| Rhombus | Paladino-chefe, durão, curto e direto. Poucas palavras |
| Vree | Escriba-chefe: técnica, seca, didática. Vocabulário preciso, explica sem emoção |
| John Maxson | Ancião velho, autoritário, peso de comando. Frases longas e solenes, voz de comando |
| Lieutenant (Tenente) | Supermutante inteligente: frio, clínico, desprezo calmo. Português correto, vocabulário científico, sem gíria |
| The Master | Ser fundido de muitas pessoas e máquina; megalomaníaco, ora sedutor, ora furioso. Retórica de grandeza; alterna "eu" e "nós". Fala sobre "a Unidade" e "os Escolhidos" |

### 6.2 Principais sem voz
| Personagem | Tom |
|---|---|
| Seth | Capitão da guarda de Shady Sands: direto, protetor, desconfiado de estranhos, linguagem de soldado simples |
| Razlo | Médico idoso e gentil, sarcástico com os tolos ("já vi Brahmin com mais cérebro que você") |
| Agatha | Anciã mística e carinhosa; "meu bem" no lugar de "dearie"; fala de "karma" e de "sentir" coisas |
| Ian | Guarda jovem, prestativo |
| Tycho | Ranger (Vigia) educado, culto, calmo: "inglês formal" vira português correto e polido |
| Neal | Dono do bar de Junktown: direto, de poucas palavras, sentimental com a urna da esposa |
| Vinnie, Skulz | Capangas e gangue: gíria de rua, ameaça e bravata |
| Sinthia | Prostituta cansada: "meu bem", "benzinho", leve ironia |
| Bob, Doc Morbid | Bob: vendedor de rua falante; Morbid: macabro e frio, humor negro |
| Garl Death-Hand | Líder dos Khans: ameaçador, arcaico, retórica de vingança |
| Prole da Catedral (Iniciantes, Guardas) | Fanáticos reverentes, frases rituais |
| Irmandade do Aço (Paladinos, Cavaleiros, Escribas, Iniciantes) | Militar formal, hierarquia clara |
| Invasores | Rudes, curtos, palavrões |
| Mutantes genéricos (Nightkin, guardas mutantes) | Seguem o padrão do Harry: sem artigo, infinitivo; soldados "normais" da Unidade falam seco e militar |
| Necróticos genéricos | Cansados, desconfiados, sarcásticos com "normies" |
| Computadores e terminais | Tom frio, técnico, maiúsculas onde o original tiver; sem emoção |

---

## 7. Regras de estilo (resumo)

1. **Gênero:** com o jogador, sempre neutro: "você voltou sem nenhum arranhão". Evitar "inteiro", "herói", "bem-vindo", "obrigado" dirigidos ao jogador (usar "boas-vindas", construção sem gênero); sem barra tipo "(a)". Onde o jogo tem duas versões (`_F`/`_M`, `laura0m`/`laura0f`), cada uma no seu gênero. "Habitante do Refúgio" é neutro.
2. **Números:** em **fala com voz**, por extenso: "quinhentos em Hub Script", "Refúgio Treze". Em texto **sem voz**, como no original (500, Refúgio 13).
3. **Reticências:** `...` ASCII. Hífen ASCII `-` para gagueira; travessão: `-` ou vírgula.
4. **Aspas:** retas `"..."`. Apóstrofo reto `'`.
5. **cp1252:** só caracteres de Windows-1252. Sem emoji, aspas curvas, `…`, setas.
6. **Formato:** `{número}{som}{texto}`: só o terceiro campo muda. Não quebrar linha dentro da fala. Variáveis (`%d`, `%s`, `{...}`) intactas.
7. **Rubricas** `[The Overseer sighs]`: em fala com voz viram direção de estilo; em texto sem voz traduzir entre colchetes.
8. **Palavrão:** mesma força do original. **Erro proposital:** continua erro em PT (Harry).
9. **Maiúsculas:** termos oficiais com a caixa da oficial: "Refúgio" (maiúsculo, como nome), "os Ermos", "Supermutante", "Destroçador", "Escorpião Radioativo", "Necrótico", "Invasores" (nome de grupo), "Tampas" (quando for a moeda nomeada), "Armadura Potente", "Holodisco"; "o Mestre", "a Unidade", "os Tanques" (do Mestre), "Irmandade do Aço", "Chama Sagrada", "Ancião" (cargo, maiúsculo).
10. **Variantes de grafia do inglês** (Gunrunners/Gun Runners, Pip Boy/Pip-Boy, Rad Scorpion/Radscorpion, Deathclaw/Death Claw, West Tech/West Tek, Rad-Away/RadAway, Nuka Cola/Nuka-Cola): **uniformizar** pela forma deste glossário.
11. **Nunca inventar palavra.** Termo não listado: consultar `termo_oficial.py`; sem oficial, português comum e claro.

---

## 8. Observações de grafia

1. Número na voz = extenso, sem voz = original (7.2).
2. O Supervisor usa "chip controlador", "chip de água" e "chip substituto"; o Narrador, "chip de controle de purificação da água". Todos válidos.
3. "Seth" (Shady Sands) e "Set" (Necropolis) não podem ser confundidos.
4. "Lieutenant" vira "Tenente" no texto; arquivo de voz, ficha e pasta continuam "Lieutenant".
5. "Hub Script" e "Hub Bucks" coexistem [SEM OFICIAL].

---

## 9. Dublagem e terminologia

O texto falado de cada personagem sai do `.msg` final (`pipeline/falas_do_msg.py`), de modo que a voz usa os mesmos termos deste glossário: Refúgio, Supervisor, Destroçador, Necrótico, os Ermos, Invasores e os demais. A única diferença entre legenda e voz é o que a leitura em voz alta exige (números por extenso, por exemplo; ver 7.2).

---

## 10. Equivalências adotadas (forma comum -> forma do glossário)

| Forma comum (evitada) | Forma adotada |
|---|---|
| Vault (feminino, "a Vault") | Refúgio (masculino, "o Refúgio") |
| Vault 13 | Refúgio 13 |
| Overseer | Supervisor / Supervisora |
| radscorpion / Radscorpion | Escorpião Radioativo |
| Deathclaw / Death Claw | Destroçador |
| Super Mutant / supermutante | Supermutante |
| ghoul | Necrótico |
| Ermo / terra devastada | os Ermos |
| caps / tampinhas | Tampas |
| saqueadores / Raiders | Invasores (Raiders); saqueador = só scavenger |
| Holotape / Holodisk | Holodisco |
| Buffout | Anabol |
| Power Fist / Punho Atômico | Punho Potente |
| Armadura Atômica | Armadura Potente |
| Elder (inglês) | Ancião |
| Filhos da Catedral | Prole da Catedral [SEM OFICIAL, pelo padrão de "Prole do Átomo"] |
| Floater / Centaur / Mole Rat | Flutuador / Centauro [SEM OFICIAL] / Rato-Toupeira |
| Robobrain | Robomente |
| chems / droga | Narcos |
| Rifle (Rifle de Caça, de Assalto...) | Fuzil (Fuzil de Caça, de Assalto, de Precisão) |
| Espingarda | Escopeta |
| Lança-Foguetes (Missile Launcher) | Lança-Mísseis |
| Geladeira | Refrigerador |
| Espetinho de Iguana | Iguana no Espeto |
| Plaquetas de Identificação | Plaquetas |
| Radscorpion item (Cauda de Radscorpion) | Cauda de Escorpião Radioativo |
| Pontos de Ação (PA) | igual (confirmado oficial) |
| Perícia Melee = Corpo a Corpo | Armas Brancas (Melee Weapons); "corpo a corpo" para HtH |
| Lockpick = Arrombamento / Steal = Furto / Repair = Reparo / Barter = Barganha / Sneak = Furtividade | Arrombamento / Roubar / Consertar / Negociação / Furtividade |
| Outdoorsman = Vida ao Ar Livre | Natureba |
| Better Criticals = Críticos Melhores / Strong Back = Costas Fortes / Sharpshooter = Bom de Mira / Sniper = Atirador de Elite / Survivalist, Lifegiver, Action Boy, Fortune Finder, Mysterious Stranger, Ranger, Scrounger, Explorer, Ghost, Night Person, Bloody Mess | Melhores Acertos Críticos / Casca-Grossa / Atirador de Elite / Franco-atirador / Sobrevivente, Vitalidade, Homem de Ação, Descobridor de Fortunas, Estranho Misterioso, Vigia, Parasita, Explorador, Fantasma, Notívago, Caos Sangrento |
| Dependente de Drogas / Resistente a Drogas | Dependente de Narcos / Resistente a Narcos |
| Irradiado | Radioativo(a) |
| Research Facility = Instalação de Pesquisa | Complexo de Pesquisas |
| Cartuchos de Espingarda | Cartuchos de Escopeta |

---

## 11. Termos consolidados da tradução

Referência única para a revisão. Origem: os termos novos registrados pelos 43 lotes de tradução (217 itens, deduplicados aqui) mais uma varredura por script nos 694 JSON de `traducao/trabalho/` (35.220 pares en/pt) atrás do mesmo termo inglês com formas diferentes entre lotes. Fonte: [OFICIAL] = confere em `pipeline/termo_oficial.py`; [SEM OFICIAL] = escolhida em português comum. A coluna "Divergências" lista as formas que a revisão trocou pela forma escolhida (a contagem é de entradas).

### 11.1 Termos com forma divergente entre lotes (trocar)

| Inglês | Forma escolhida | Fonte | Divergências encontradas (trocar) |
|---|---|---|---|
| Scav / Scavs (Adytum) | **Saqueador(a) / Saqueadores** | [OFICIAL] scavenger = Saqueador | "Scav(s)" em ~9 entradas (LORRIAN, OBJ_DUDE); "Catadores" (IAN) |
| Watershed (Necropolis) | **Galpão de Água** (minúsculo no meio da frase: galpão de água) | [SEM OFICIAL] | "Watershed" (CHILDMEM, IAN, KATJA, TYCHO, MAP, WORLDMAP, PIPBOY); "Bacia hidrográfica" (OBJ_DUDE); "Reservatório" (SET); "Reservatório de Água" (SCRNAME) |
| Hub Script(s) (moeda) | **Hub Script** (sing.), **Hub Scripts** (pl.). "Hub Bucks" continua como nome separado (glossário 3) | [SEM OFICIAL] | "Scripts" sem "Hub" (16 entradas, ex.: CARGRD "400 Scripts"); "Script" sozinho |
| bucks (genérico) | **pratas** | [SEM OFICIAL] | "Hub Bucks" usado como genérico; "grana" (RUTGER, informal ok) |
| Master Merchant | **Mestre Comerciante** (padrão Mestre Escriba/Cavaleiro) | [SEM OFICIAL] | "Comerciante-Chefe" (hub-8) |
| Mother Deathclaw | **Destroçador Fêmea** | [OFICIAL] Deathclaw = Destroçador | "Destroçador Mãe" (SCRNAME) |
| Deathclaw Spawn | **Cria de Destroçador** | [SEM OFICIAL] | "Filhote de Destroçador" |
| Master's Pet | **Mascote do Mestre** | [SEM OFICIAL] | "Animal de Estimação do Mestre" |
| Undergrounder (necrótico do subsolo) | **Morador do Subsolo** / necrótico do subsolo | [SEM OFICIAL] | "Subterrâneo" (PRO_CRIT) |
| Underground (gangue do Hub) | **Underground** (nome próprio, mantido) | [SEM OFICIAL] (a oficial traduz "Underground" adjetivo = Subterrâneo) | "Subsolo" (BUTCH, tópico); "Subterrâneo" quando é o grupo. Adjetivo comum ("underground farms") continua "subterrâneo" |
| Armory (loja do Hub) | **Arsenal** | [OFICIAL] | "Armory" mantido (5 entradas: OBJ_DUDE e outras). |
| Doctor (profissão) | **Médico/Médica** ("o médico"); "Doc/Doutor" só como título antes do nome (Doutor Wu) | [OFICIAL] Doctor = Médico | "doutor" como profissão em DOCWU, FLASH, FGTCARVN, GRETCH, TALIUS (13 entradas) |
| Farmer | **Fazendeiro/Fazendeira** | [SEM OFICIAL] | "Agricultor" (CHUCK, AGATHA, OBJ_DUDE, 4 entradas) |
| Thug | **Bandido/Bandida** | [OFICIAL] | "Capanga" (3: DEPFRY, FRY, KANE), "Brutamontes" (MARCELLE, ZARK) |
| Mad Scientist | **Cientista Maluco/Maluca** | [OFICIAL] | "Cientista Louco" (4 entradas) e SCRNAME "Cientista Louco" |
| Psycho (droga) | **Psycho** | [OFICIAL] | "Psico" (9 entradas, conferir se é a droga e não o adjetivo) |
| Children of the Cathedral | **Prole da Catedral** | [SEM OFICIAL] (padrão "Prole do Átomo") | "Filhos da Catedral" (PRO_SCEN, 4 entradas) |
| Hall (tópico) | **Salão** | [SEM OFICIAL] | "Hall" (1 entrada) |
| Barter (perícia / botão) | **Negociação** | [OFICIAL] | "Barganha" (BARTER.MSG "Clique em Barganha", SSGUIDE "barganha"), "Barter" ficando em inglês em 6 entradas, exceto nomes (Barterman, Barter Street) |
| Caravan Driver / Teamster | **Motorista de Caravana** (cargo); "carreteiro" só em fala solta | [SEM OFICIAL] | "Condutor da Caravana" (SCRNAME), "carreteiro" |
| Hubber / Hubbian | **habitante do Hub** (exceção: o trocadilho "Hubbers" de HAROLD fica) | [SEM OFICIAL] | "Morador do Hub" (SCRNAME), "Hubber" |
| skag(s) (gíria do Hub) | **skag(s)** (mantido; nome próprio Skag igual) | [SEM OFICIAL] | "escória" (CALEB), "pilantra(s)" (BILLY, HBILLIE, MISSBRO), "lixo" (HGENCVAN), "viciado" (8). Usar "viciado" só onde o texto fala de narcos |
| Mole Rat | **Rato-Toupeira** (pl. Ratos-Toupeira) | [OFICIAL] | "Toupeira" solto em PRO_CRIT/outros |
| Mantis | **Mantis** como no inglês quando for nome da criatura (PRO_CRIT hoje "Manti"); a descrição explica "louva-a-deus" | [SEM OFICIAL] | "Manti" (PRO_CRIT/PROTO, plural latino do original), "Mantis" (SCRNAME), "louva-a-deus" em encontros |
| Dog | **Cachorro** | [OFICIAL] | "Cão" (12 entradas) |
| Workbench | **Bancada** | [OFICIAL] | "Bancada de Trabalho" |
| Bookshelf | **Estante de Livros** | [OFICIAL] | "Estante" |
| Water Pump | **Bomba de Água** | [OFICIAL] | "Bomba d'Água" |
| Airlock | **Trava de Ar** | [OFICIAL] | "Eclusa" (SCRNAME) |
| Alien Blaster | **Disparador Alienígena** | [OFICIAL] | "Blaster Alienígena" (PRO_ITEM) |
| Ripper (arma) | **Estripador** | [OFICIAL] | "Ripper" (a gangue Rippers continua em inglês) |
| Debris | **Destroços** | [OFICIAL] | "Entulho" |
| Floor | **Piso** | [OFICIAL] | "Chão" |
| Head Knight / Head Paladin (Brotherhood) | **Cavaleiro-Chefe** / **Paladino-Chefe** (são cargos diferentes no original; Master Knight = Mestre Cavaleiro) | [SEM OFICIAL] | Rhombus aparece ora como Cavaleiro-Chefe, ora Paladino-Chefe/Mestre Cavaleiro; conferir o título original em cada fala |
| Glower / Glowing One | **Brilhante** (Glower) / **Resplandecente** (Glowing One, oficial) | [OFICIAL] só Glowing One | trocas entre os dois nomes (6 e 2 entradas) |

### 11.2 Termos novos dos tradutores (forma escolhida, sem divergência encontrada)

| Inglês | Forma escolhida | Fonte |
|---|---|---|
| hit point(s) / experience points | pontos de vida / pontos de experiência | [SEM OFICIAL] (Action Points = Pontos de Ação é [OFICIAL]) |
| Min ST | FOR mín. | [SEM OFICIAL] |
| Journeyman Knight / Scribe | Cavaleiro Oficial / Escriba Oficial | [SEM OFICIAL] |
| Senior Initiate / Senior Paladin | Iniciante Sênior / Paladino Sênior | [SEM OFICIAL] |
| Initiate | Iniciante | [OFICIAL] |
| Master's Child / Thug / Guard | Filho / Bandido / Guarda do Mestre | [SEM OFICIAL] |
| Mad Glowing One | Resplandecente Maluco | [SEM OFICIAL] |
| Nasty Radscorpion | Escorpião Radioativo Agressivo | [OFICIAL] base Escorpião Radioativo |
| Peasant / Townsman / Traveler / Mercenary / Bum | Camponês / Morador / Viajante / Mercenário / Mendigo | [SEM OFICIAL] |
| Footlocker / Locker | Armário | [OFICIAL] |
| Shelves / Dresser | Prateleiras / Cômoda | [OFICIAL] Dresser |
| BB gun | arma de pressão (evita "espingarda") | [SEM OFICIAL] |
| Brahma (PRO_CRIT) | Brahmin | [OFICIAL] |
| chems / chemgie / chem craver | Narcos / viciado em narcos | [OFICIAL] |
| Dog Tags | Plaquetas | [OFICIAL] |
| Thieves Circle | Círculo dos Ladrões | [SEM OFICIAL] |
| Big Three | os Três Grandes | [SEM OFICIAL] |
| Mad Man | maluco | [SEM OFICIAL] |
| caravan crew / caravan train | equipe da caravana / comboio de caravanas | [SEM OFICIAL] |
| vault (cofre de aço) / strongbox / lockbox | cofre (Vault de lugar = Refúgio) | [SEM OFICIAL] |
| child killer | infanticida | [SEM OFICIAL] |
| bitch / bastard / son of a bitch | desgraçada/desgraçado / filho da puta | [SEM OFICIAL] |
| Deputy (Fry) | Agente Fry | [OFICIAL] Deputy = Agente |
| Police Station | Delegacia | [SEM OFICIAL] |
| Weapon Store / Shop | Loja de Armas | [SEM OFICIAL] |
| Prevent and Survey | Prevenir e Vigiar | [SEM OFICIAL] |
| Lockpicks / Electronic Lockpicks | gazuas / Gazuas Eletrônicas | [SEM OFICIAL] (a oficial só traz "Módulo de Arrombamento"; a perícia Lockpick = Arrombamento) |
| Flares | cápsulas sinalizadoras | [OFICIAL] |
| Beth's Weapon Shop & Rumor Mill | Loja de Armas & Fábrica de Boatos da Beth | [SEM OFICIAL] |
| snake eyes | dois uns | [SEM OFICIAL] |
| Merchant's Chamber | Câmara dos Comerciantes | [SEM OFICIAL] |
| Job Post | Quadro de Empregos | [SEM OFICIAL] |
| Greeter | Recepcionista | [SEM OFICIAL] |
| Wastes of the Wastes | Os Ermos dos Ermos | [OFICIAL] Wasteland = Ermo |
| Old Town, Heights, Barter Street, Thunder Ave., Water Merchants, Merchant Market, Far Go Traders, Maltese Falcon, Friendly Lending Company, Scrapheap, Angel's Boneyard | mantidos em inglês (nomes próprios; glossário 1.3, 1.4) | [SEM OFICIAL] |
| Lou / Lutenant (apelido de Lieutenant dos Supermutantes) | Tene / Tenenti (Tene Nente) | [SEM OFICIAL] |
| Zombies (gangue necrótica) | Zumbis | [OFICIAL] |
| Ghoul Manager / Lookout / refugee | Gerente Necrótico / Vigia Necrótico / refugiado necrótico | [OFICIAL] ghoul = Necrótico |
| Coke bottle / steam truck | garrafa de Coca-Cola / caminhão a vapor | [SEM OFICIAL] |
| Elder / High Elder | Ancião / Alto Ancião | [OFICIAL] |
| Master Scribe / Master Knight | Mestre Escriba / Mestre Cavaleiro | [SEM OFICIAL] |
| Council Room / Elders' Rooms | Sala do Conselho / Aposentos dos Anciões | [SEM OFICIAL] |
| Supply room / Ordinance | almoxarifado (a oficial traz "Sala de Suprimentos") / o Armamento | [OFICIAL] / [SEM OFICIAL] |
| Systolic Motivator | Motivador Sistólico | [SEM OFICIAL] |
| 10mm JHP/AP, .44 Magnum JHP/FMJ, 14mm AP, .223 FMJ, 5mm JHP/AP | ponta oca (JHP), perfurante (AP), FMJ mantido | [SEM OFICIAL] |
| [Failed Lie] / [Successful Lie] | [Mentira Mal-Sucedida] / [Mentira Bem-Sucedida] | [SEM OFICIAL] |
| Dexterity booster | estimulante de destreza | [SEM OFICIAL] |
| Brother (título) | Irmão (nome partido tipo "Olá, Irmão " mantém o espaço final) | [SEM OFICIAL] |
| learning room / Computer Skills / Manufacturing | sala de estudos / habilidades de informática / Fabricação | [SEM OFICIAL] |
| Strange Army / Missing Caravans (palavras-chave) | Exército Estranho / Caravanas Desaparecidas | [SEM OFICIAL] |
| Knights Templar / Ancient Order | Cavaleiros Templários / Ordem Antiga | [SEM OFICIAL] |
| level (andar de prédio) | andar | [SEM OFICIAL] |
| Vault Location Disk | Disco de Localização de Refúgio | [SEM OFICIAL] |
| Caravan traders | comerciantes da Caravana | [SEM OFICIAL] |
| marauders | bandidos (a oficial traz "Predador", sentido diferente) | [SEM OFICIAL] |
| scrapper / Hubba hubba | "se virar na briga" / Fiu-fiu | [SEM OFICIAL] |
| Followers' Children | Prole da Catedral / a Prole; Children's Cathedral = Catedral da Prole | [SEM OFICIAL] |
| vibro-blade / vibro-knife | lâmina vibratória / faca vibratória | [SEM OFICIAL] |
| Prime (mutant) / Normies / Normals | Normais Primários / Normal, Normais | [SEM OFICIAL] |
| Tarot: Hierophant, Tower, Emperor, Fool, Prince of Wands/Swords | Hierofante, Torre, Imperador, Louco (oficial "Tolo"; mantido Louco por ser carta), Príncipe de Paus/Espadas | [OFICIAL] / [SEM OFICIAL] |
| gypsy | cigano | [SEM OFICIAL] |
| Pieces be with you | Que os pedaços estejam com você! | [SEM OFICIAL] |
| Playground dos Destroçadores | Parquinho dos Destroçadores | [SEM OFICIAL] |
| Followers' Guard / Scout; Follower Scouts | Guarda / Batedor(a) dos Seguidores; Batedores dos Seguidores | [SEM OFICIAL] |
| The Hole (Blades) | o Buraco | [SEM OFICIAL] |
| PIPBoy | Pip-Boy | [OFICIAL] |
| Deathslayer / Deathstalker | Matador da Morte / Espreitador da Morte | [SEM OFICIAL] |
| Thinker Nightkin | Nightkin Pensador(a) (Nightkin mantido) | [SEM OFICIAL] |
| Scholar / Chanter | Erudito / Cantor da Prole | [SEM OFICIAL] |
| power strip | régua de tomadas | [SEM OFICIAL] |
| John Law (gíria de polícia) | seu xerife | [SEM OFICIAL] |
| [Done] / [More] | [Pronto] / [Mais] | [SEM OFICIAL] |
| Glowing Ghoul | Necrótico Brilhante | [OFICIAL] (só a máscara) |
| Pan-Immunity Virion / Research Assistant | Viral de Pan-imunidade / Assistente de Pesquisa | [OFICIAL] |
| Lab Technician | Técnico(a) de Laboratório | [SEM OFICIAL] |
| Pass Key | chave de acesso | [SEM OFICIAL] |
| Federal Bureau of Investigation | Departamento Federal de Investigação | [SEM OFICIAL] |
| Mariposa Military Base / Power Terminus | Base Militar Mariposa / Terminal de Energia | [SEM OFICIAL] |
| OFF-LINE / ON-LINE | OFFLINE / ONLINE | [SEM OFICIAL] |
| Alpha / Gamma / Omicron / Sigma / Delta / Beta (setores) | Alfa / Gama / Ômicron / Sigma / Delta / Beta | [SEM OFICIAL] |
| the Vats (FEV) / vats genérico | os Tanques / tanques | [SEM OFICIAL] (a oficial "V.A.T.S." é outra coisa) |
| dip / dipping (nos Tanques) | mergulho / mergulhado | [SEM OFICIAL] |
| Chosen Ones | Escolhidos | [SEM OFICIAL] |
| slug | lesma (munição) | [SEM OFICIAL] |
| Over / Command out (rádio) | Câmbio / Comando, desligo | [SEM OFICIAL] |
| Hall pass | passe livre | [SEM OFICIAL] |
| Father (Morpheus/Lasher) | Padre | [SEM OFICIAL] |
| Dark (palavra-chave) | Escuridão | [SEM OFICIAL] |
| Sanctum / Inner Sanctum / Auditorium / Corridor | Santuário / Santuário Interno / Auditório / Corredor | [OFICIAL] Sanctum |
| High Priest / Priestess (Jain) | Sumo Sacerdote / Sacerdotisa Jain | [SEM OFICIAL] |
| Holy One / Holiest of Holies | o Santo / o Santo dos Santos | [SEM OFICIAL] |
| Nexus of Rebirth | Nexo do Renascimento | [SEM OFICIAL] |
| pure-strain human / master race | humano de linhagem pura / raça superior | [SEM OFICIAL] |
| Lost Vault | Refúgio Perdido | [OFICIAL] Vault = Refúgio |
| my child (neutro) | minha criança | [SEM OFICIAL] |
| Nullifier / nullified | Anulador / anulado | [SEM OFICIAL] |
| psyker / braindrains | psíquico / sugadores de cérebro | [SEM OFICIAL] |
| Hearts (cartas) | Copas | [SEM OFICIAL] |
| Gift Shoppe | Loja de Presentes | [SEM OFICIAL] |
| Servitor | Servitor (mantido) | [SEM OFICIAL] |
| codescram | embaralhamento de códigos | [SEM OFICIAL] |
| Traders (CHILD) | Comerciantes | [OFICIAL] |
| Flower Child (Dane) | Criança-Flor | [SEM OFICIAL] |
| Mantis (encontro) | louva-a-deus | [SEM OFICIAL] |
| police box / gangers / baptismal | cabine de polícia / membros de gangue / batistério | [SEM OFICIAL] / [OFICIAL] ganger |
| Cathedral Screwover Plan | Plano Ferra-Tudo da Catedral | [SEM OFICIAL] |
| slot machine | caça-níquel | [OFICIAL] |
| Psychics / Experiments | Psíquicos / Experimentos | [SEM OFICIAL] |
| Crypts / Fools (gangues) | Criptas (sing. Cripta) / Tolos (sing. Tolo) | [OFICIAL] Fool = Tolo |
| deadlands | terras mortas | [SEM OFICIAL] |
| Watershed / Booze | ver 11.1 / Bebida | [OFICIAL] Booze |
| Ton, 2,000 pounds | 2.000 libras (mantido como o original) | [SEM OFICIAL] |
| Nightkin, mutie | Nightkin; mutie = mutante | [SEM OFICIAL] |

Divergências menores já vistas e **resolvidas aqui**: "trader/merchant" = **Comerciante** (203 entradas; só "Far Go Traders" fica em inglês; trocar os 31 "Mercador(es)", inclusive Traders de CHILD); "Sentinela" (oficial) para sentry e "Vigia" só para Ranger/lookout; "Prole da Catedral" também para "Membro da Prole".

### 11.3 Nomes de itens (GAME/PRO_ITEM), referência rápida

Nomes completos em `traducao/trabalho/GAME/PRO_ITEM.MSG.json` (campo en/pt das entradas de número par). Divergências com a oficial já tratadas em 11.1 (Bookshelf, Workbench, Alien Blaster, Ripper). "Bug" = Escuta (aparelho de escuta; a oficial "Inseto" é o animal) e "Guns and Bullets" = Armas e Balas (revista; oficial "Armas e Projéteis" sem uso aqui) mantidos.


```
.223 FMJ = .223 FMJ
.223 Pistol = Pistola .223
.44 magnum FMJ = Magnum .44 FMJ
.44 Magnum JHP = Magnum .44 JHP
10mm AP = 10mm AP
10mm JHP = 10mm JHP
10mm Pistol = Pistola 10mm
10mm SMG = Submetralhadora 10mm
12 ga. Shotgun Shells = Cartuchos de Escopeta 12 ga.
14mm AP = 14mm AP
14mm Pistol = Pistola 14mm
5mm AP = 5mm AP
5mm JHP = 5mm JHP
9mm ball = 9mm Padrão
9mm Mauser = 9mm Mauser
Access Card = Cartão de Acesso
Alien Blaster = Disparador Alienígena
Alpha Experiment Disk = Disco do Experimento Alfa
Antidote = Antídoto
Assault Rifle = Fuzil de Assalto
Back Pack = Mochila
Bag = Saco
BB's = BBs
Beer = Cerveja
Big Book of Science = Grande Livro da Ciência
Blue Pass Key = Chave de Acesso Azul
Bones = Ossos
Bookcase = Estante de Livros
Bookshelf = Estante
Booze = Bebida
Bottle Caps = Tampas de Garrafa
Box = Caixa
Box Of Noodles = Caixa de Macarrão
Brass Knuckles = Soco-Inglês
Briefcase = Maleta
Brotherhood Armor = Armadura da Irmandade
Brotherhood History = História da Irmandade
Brotherhood Honor Code = Código de Honra da Irmandade
Brotherhood Tape = Holodisco da Irmandade
Buffout = Anabol
Bug = Escuta
Cattle Prod = Bastão Elétrico para Gado
Chemistry Journals = Revistas de Química
Club = Clava
COC Badge = Distintivo da Catedral
Combat Armor = Armadura de Combate
Combat Knife = Faca de Combate
Combat Shotgun = Escopeta de Combate
Crate = Caixote
Crowbar = Pé de Cabra
Deans Electronics = Deans Electronics
Delta Experiment Disk = Disco do Experimento Delta
Desert Eagle .44 = Desert Eagle .44
Desk = Mesa
Doctor's Bag = Bolsa de Médico
Dog Tags = Plaquetas
Dresser = Cômoda
Dynamite = Dinamite
Electronic Lock Pick = Gazua Eletrônica
Explosive Rocket = Foguete Explosivo
FEV Disk = Disco de FEV
Field Switch = Interruptor de Campo
First Aid Book = Livro de Primeiros Socorros
First Aid Kit = Kit de Primeiros Socorros
Flamer = Lança-Chamas
Flamethrower Fuel = Combustível de Lança-Chamas
Flare = Cápsula Sinalizadora
Flower = Flor
Footlocker = Armário
Fridge = Refrigerador
Fruit = Fruta
Fuzzy Painting = Pintura Felpuda
Gatling Laser = Laser Gatling
Geiger Counter = Contador Geiger
Gold Locket = Medalhão de Ouro
Grenade (Frag) = Granada de Fragmentação
Grenade (Plasma) = Granada de Plasma
Grenade (Pulse) = Granada de Pulso
Guns and Bullets = Armas e Balas
Hardened Power Armor = Armadura Potente Reforçada
Heavy Healing = Cura Pesada
Hunting Rifle = Fuzil de Caça
Ice Chest = Caixa de Gelo
Iguana Stand = Barraca de Iguana
Iguana-on-a-stick = Iguana no Espeto
Junk = Sucata
Key = Chave
Key Ring = Chaveiro
Knife = Faca
Laser Pistol = Pistola Laser
Laser Rifle = Fuzil Laser
Leather Armor = Armadura de Couro
Leather Jacket = Jaqueta de Couro
Light Healing = Cura Leve
Lighter = Isqueiro
Lock Picks = Gazuas
Locker = Armário
Maxson's History = História de Maxson
Maxson's Journal = Diário de Maxson
Medium Healing = Cura Média
Mentats = Mentats
Metal Armor = Armadura de Metal
Micro Fusion Cell = Célula de Microfusão
Military Base Security Code = Código de Segurança da Base Militar
Minigun = Minigun
Molotov Cocktail = Coquetel Molotov
Motion Sensor = Sensor de Movimento
Motor = Motor
Mutant Transmissions = Transmissões dos Mutantes
Necklace = Colar
Nuka-Cola = Nuka-Cola
Plasma Pistol = Pistola de Plasma
Plasma Rifle = Fuzil de Plasma
Plastic Explosives = Explosivo Plástico
Power Fist = Punho Potente
Powered Armor = Armadura Potente
Psychic Nullifier = Anulador Psíquico
Psycho = Psycho
Rad-X = Rad-X
RadAway = RadAway
Radio = Rádio
Red Pass Key = Chave de Acesso Vermelha
Red Ryder BB Gun = Red Ryder BB Gun
Red Ryder LE BB Gun = Red Ryder LE BB Gun
Regulator Transmission = Transmissão dos Regulators
Remains of Gizmo = Restos de Gizmo
Reserved Item = Item Reservado
Ripper = Estripador
Robes = Túnica
Rock = Pedra
Rocket AP = Foguete AP
Rocket Launcher = Lança-Foguetes
Rope = Corda
Scorpion Tail = Cauda de Escorpião
Scout Handbook = Manual do Escoteiro
Security Card = Cartão de Segurança
Security Disk = Disco de Segurança
Shelves = Prateleiras
Shotgun = Escopeta
Sledgehammer = Marreta
Small Dusty Box Of Some Sort = Caixinha Empoeirada de Algum Tipo
Small Energy Cell = Célula de Energia Pequena
Small Piece Of Machinery = Pequena Peça de Maquinário
Small Statuette = Estatueta Pequena
Sniper Rifle = Fuzil de Precisão
Spear = Lança
Spiked Knuckles = Soco-Inglês com Espinhos
Stealth Boy = Stealth Boy
Stimpak = Stimpak
Stuff = Coisas
Super Sledge = Super Marreta
Super Stimpak = Super Stimpak
Table = Mesa
Tandi = Tandi
Tangler's Hand = Mão de Tangler
Tape = Fita
Tape Recorder = Gravador de Fita
Technical Manual = Manual Técnico
Tesla Armor = Armadura Tesla
Throwing Knife = Faca de Arremesso
Tool = Ferramenta
Tool Board = Painel de Ferramentas
Turbo Plasma Rifle = Fuzil de Plasma Turbo
Urn = Urna
Vault Records = Registros do Refúgio
Vree's Experiment Disk = Disco de Experimento de Vree
Watch = Relógio
Water Chip = Chip de Água
Water Flask = Cantil de Água
Workbench = Bancada de Trabalho
Yellow Pass Key = Chave de Acesso Amarela
You Have No Idea = Você Não Faz Ideia
```

### 11.4 Criaturas e NPCs (GAME/PRO_CRIT)

Nomes próprios iguais ao inglês foram omitidos. Divergências já tratadas em 11.1.

```
Apprentice Knight = Cavaleiro Aprendiz
Apprentice Scribe = Escriba Aprendiz
Bloody Floater = Flutuador Sangrento
Boy = Menino
Brahma = Brahmin
Bum = Mendigo
Cathedral Student = Estudante da Catedral
Cave Rat = Rato de Caverna
Child of the Cathedral = Prole da Catedral
Citizen = Cidadão
Combat Armor Female = Mulher de Armadura de Combate
Coyote = Coiote
Dead Traveler = Viajante Morto
Deadly Nightkin = Nightkin Letal
Deadly Super Mutant = Supermutante Letal
Deathclaw = Destroçador
Deathclaw Spawn = Cria de Destroçador
Deputy Fry = Agente Fry
Doctor = Médico
Dog = Cachorro
Egg = Ovo
Eyeball, Mk II = Globo Ocular, Mk II
Farmer = Fazendeiro
Floater = Flutuador
Floating Eye = Olho Flutuante
Garl's Advisor = Conselheiro de Garl
Ghoul = Necrótico
Ghoul Guard = Guarda Necrótico
Girl = Menina
Glower = Brilhante
Glowing One = Resplandecente
Great Mantis = Grande Manti
Greater Centaur = Centauro Maior
Greater Mole Rat = Rato-Toupeira Maior
Guard = Guarda
Initiate Knight = Cavaleiro Iniciante
Initiate Scribe = Escriba Iniciante
Journeyman Knight = Cavaleiro Oficial
Journeyman Scribe = Escriba Oficial
Junior Paladin = Paladino Júnior
Large Brahma = Brahmin Grande
Leather Jacket Man = Homem de Jaqueta de Couro
Leather Jacket Woman = Mulher de Jaqueta de Couro
Lesser Centaur = Centauro Menor
Lesser Mole Rat = Rato-Toupeira Menor
Loser = Perdedor
Lowly Peasant = Camponês Humilde
Mad Glowing One = Resplandecente Maluco
Mad Super Mutant = Supermutante Louco
Male Combat Armor = Homem de Armadura de Combate
Male Guard = Guarda Homem
Man = Homem
Man in Leather Armor = Homem de Armadura de Couro
Mantis = Manti
Master = Mestre
Master Nighkin = Nightkin Mestre
Master's Child = Filho do Mestre
Master's Guard = Guarda do Mestre
Master's Pet = Mascote do Mestre
Master's Thug = Bandido do Mestre
Mean Pig Rat = Pig Rat Malvado
Mean Super Mutant = Supermutante Cruel
Mercenary = Mercenário
Merchant = Comerciante
Mindless Ghoul = Necrótico Sem Mente
Mother Deathclaw = Destroçador Fêmea
Mysterious Stranger = Estranho Misterioso
Nasty Radscorpion = Escorpião Radioativo Agressivo
Nightkin Guard = Guarda Nightkin
Overseer = Supervisor
Paladin = Paladino
Peasant = Camponês
Person In Power Armor = Pessoa de Armadura Potente
Person in Robes = Pessoa de Túnica
Powered Armor = Armadura Potente
Radiated Rat = Rato Radioativo
Radscorpion = Escorpião Radioativo
Raider = Invasor
Raider Guard = Guarda Invasor
Robed Man = Homem de Túnica
Robed Woman = Mulher de Túnica
Robobrain = Robomente
Scribe = Escriba
Senior Initiate Knight = Cavaleiro Iniciante Sênior
Senior Initiate Scribe = Escriba Iniciante Sênior
Senior Knight = Cavaleiro Sênior
Senior Paladin = Paladino Sênior
Senior Scribe = Escriba Sênior
Sheriff Greene = Xerife Greene
Stranger = Estranho
Super Mutant = Supermutante
Super Mutant Guard = Guarda Supermutante
Super Mutant Lieutenant = Tenente Supermutante
Super Mutant Medic = Médico Supermutante
Technician = Técnico
Thug = Bandido
Tough Nightkin = Nightkin Durão
Tough Radiated Rat = Rato Radioativo Durão
Tough Rat = Rato Durão
Tough Super Mutant = Supermutante Durão
Townsman = Morador
Townswoman = Moradora
Traveler = Viajante
Undergrounder = Subterrâneo
Vault Dweller = Habitante do Refúgio
Vault Overseer = Supervisor do Refúgio
Woman = Mulher
Worker = Trabalhador
Zombie = Zumbi
Zombie Guard = Guarda Zumbi
```

### 11.5 Nomes de personagens, locais e objetos de script (GAME/SCRNAME)

Usados no texto "Você vê ...". Nomes próprios iguais ao inglês foram omitidos. Casos que diferem da oficial e **ficam**: Carteador (Dealer, de carteado; a oficial "Negociante" é vendedor), Refrigerador (Cooler, glossário 10), Tanques (Vats). Casos que **mudam** para a oficial: ver 11.1 (Mad Scientist, Airlock, Water Pump, Debris, Floor, Dog).

```
Abandonned Shack = Barraco Abandonado
Adytowner = Morador de Adytum
Agatha's Bed = Cama de Agatha
Airlock = Eclusa
Airlock Door = Porta da Eclusa
Alarm = Alarme
Alarm Light = Luz de Alarme
Angry At You = Irritado com Você
Angry Ghoul = Necrótico Furioso
Animate Forever = Animar para Sempre
Barfly = Beberrão
Bartender = Barman
Barterman = Negociante
Blackjack Table = Mesa de Blackjack
Blades Ganger = Gangster dos Blades
Blades' Nightwatchman = Vigia Noturno dos Blades
Blades' Weaponsmaster = Mestre de Armas dos Blades
Blocked Passage = Passagem Bloqueada
Blocked Room = Sala Bloqueada
Bodyguard = Guarda-costas
Bookcase = Estante de Livros
Bookshelf = Estante de Livros
Box = Caixa
Boxing Guard = Guarda do Boxe
Brahmin Pen Smell = Cheiro do Curral de Brahmin
Briefcase = Maleta
Broken Elevator = Elevador Quebrado
Brotherhood Elder = Ancião da Irmandade
Brotherhood Guard = Guarda da Irmandade
Brotherhood Instructor = Instrutor da Irmandade
Brotherhood Knight = Cavaleiro da Irmandade
Brotherhood Locker = Armário da Irmandade
Brotherhood of Steel = Irmandade do Aço
Brotherhood of Steel Entrance = Entrada da Irmandade do Aço
Brotherhood of Steel Initiate = Iniciante da Irmandade do Aço
Brotherhood Paladin = Paladino da Irmandade
Brotherhood Paladin Guard = Guarda Paladino da Irmandade
Brotherhood Paladin Scout = Batedor Paladino da Irmandade
Brotherhood Paladin Sentry = Sentinela Paladino da Irmandade
Brotherhood Scribe = Escriba da Irmandade
Brotherhood Student = Estudante da Irmandade
Brotherhood Trainer = Treinador da Irmandade
Bulletin Board = Quadro de Avisos
Cabinet = Gabinete
Cage = Jaula
Caged Glowing One = Resplandecente Enjaulado
Caravan Driver = Condutor de Caravana
Caravan Merchant = Comerciante de Caravana
Caravan Teamster = Condutor da Caravana
Caravan Travelling = Caravana em Viagem
Caravaner = Caravaneiro
Cave = Caverna
Cave Openning = Entrada da Caverna
Cave wall = Parede da Caverna
Caves = Cavernas
Central Core = Núcleo Central
Chair = Cadeira
Chanter = Entoador
Charred Body = Corpo Carbonizado
Chem Junkie = Viciado em Narcos
Child = Criança
Child with an Attitude = Criança Atrevida
Children of the Cathedral = Prole da Catedral
Children of the Cathedral Guard = Guarda da Prole da Catedral
Children of the Cathedral Healer = Curandeiro da Prole da Catedral
Children of the Cathedral Initiate = Iniciante da Prole da Catedral
Children of the Cathedral Member = Membro da Prole da Catedral
Children of the Cathedral Patient = Paciente da Prole da Catedral
Children of the Cathedral Scholar = Erudito da Prole da Catedral
Children of the Cathedral Scout = Batedor da Prole da Catedral
Children of the Cathedral Technician = Técnico da Prole da Catedral
City = Cidade
Coast = Costa
Command Center = Centro de Comando
Commonly Said Things = Coisas Ditas Comumente
Computer = Computador
Computer Terminal = Terminal de Computador
Cooler = Refrigerador
Corpse = Cadáver
Corpse encase in odd armor = Cadáver preso em armadura estranha
Corpse encased in odd armor = Cadáver preso em armadura estranha
Corridor of Revulsion = Corredor da Repulsa
Cow = Vaca
Coyote = Coiote
Crack Assault Paladin = Paladino de Assalto de Elite
Craps Dealer = Carteador de Dados
Craps Table = Mesa de Dados
Crazed Raider = Invasor Enlouquecido
Crimson Caravan Guard = Guarda da Crimson Caravan
Crimson Caravans Merchant = Comerciante da Crimson Caravan
Crypt Ganger = Gangster dos Crypts
Damaged Force Field Emitter = Emissor de Campo de Força Danificado
Dan's Wife = Esposa de Dan
Darkness = Escuridão
Dealer = Carteador
Deathclaw = Destroçador
Deathclaw Egg = Ovo de Destroçador
Deathclaw Spawn = Filhote de Destroçador
Debris = Entulho
Decker's Guard = Guarda de Decker
Deputy Fry = Agente Fry
Desert = Deserto
Desk = Mesa
Diminishing Light = Luz Minguante
Doctor's Assistant = Assistente do Médico
Dog = Cão
Door = Porta
Door Computer = Computador da Porta
Door with blue paint on it = Porta com tinta azul
Door with red paint on it = Porta com tinta vermelha
Dr. Lorri = Dra. Lorri
Dresser = Cômoda
Dried Bones = Ossos Secos
Drunk = Bêbado
Elder = Ancião
Elder. = Ancião.
Elevator = Elevador
Elevator Door = Porta do Elevador
Elevator with blue paint on it = Elevador com tinta azul
Entrance to Map = Entrada do Mapa
Explosion = Explosão
Far Go Trader Caravanner = Caravaneiro dos Far Go Traders
Far Go Trader Guard = Guarda dos Far Go Traders
Far Go Trader Merchant = Comerciante dos Far Go Traders
Far Go Traders Merchant = Comerciante dos Far Go Traders
Farm Parts = Peças de Fazenda
Farmer = Fazendeiro
Fire = Fogo
Fisherman = Pescador
Fisherman's Son = Filho do Pescador
Flare = Cápsula Sinalizadora
Floater = Flutuador
Floor = Chão
Flower Child = Hippie
Flying Saucer = Disco Voador
Follower of the Apocalypse = Seguidor do Apocalipse
Follower Scout = Batedor dos Seguidores
Followers = Seguidores
Followers Guard = Guarda dos Seguidores
Followers Initiate = Iniciante dos Seguidores
Followers Scholar = Erudito dos Seguidores
Followers Scout = Batedor dos Seguidores
Fool Ganger = Gangster dos Fools
Footprints = Pegadas
Force Field = Campo de Força
Force Field Emitter = Emissor de Campo de Força
Fruit Jar = Pote de Frutas
Gambler = Apostador
Ganger Ghoul = Necrótico de Gangue
Ganger Leader = Líder de Gangue
Gate Guard = Guarda do Portão
Generator = Gerador
Ghoul = Necrótico
Ghoul Corpse = Cadáver de necrótico
Ghoul Guard = Guarda necrótico
Ghoul Manager = Gerente necrótico
Ghoul Peasant = Camponês necrótico
Ghoul Prisoner = Prisioneiro necrótico
Ghoul Refugee = Refugiado necrótico
Ghoul Sentry = Sentinela necrótico
Gizmo's Guard = Guarda de Gizmo
Glowing One = Resplandecente
Graffiti = Grafite
Guard = Guarda
Gunrunner = Gun Runner
Gunrunner Moat Guard = Guarda do Fosso dos Gun Runners
Gunrunners' Suitcase = Maleta dos Gun Runners
Hall of the Dead = Salão dos Mortos
Herd of Brahmin = Rebanho de Brahmin
Hightower's Guard = Guarda de Hightower
Hightower's Wife = Esposa de Hightower
Holodisk = Holodisco
Hooker = Prostituta
Hotel of the Dead = Hotel dos Mortos
Hub Police Officer = Policial do Hub
Hubber = Morador do Hub
Hubbian = Morador do Hub
Hubbian Guard = Guarda do Hub
Hubbian Merchant = Comerciante do Hub
Hubbian Police Officer = Policial do Hub
Ice Chest = Caixa de Gelo
Injured Peasant = Camponês Ferido
Invasion Mutant = Mutante da Invasão
Irradiated Rat = Rato Radioativo
Job Post = Quadro de Empregos
Junktown Casino = Cassino de Junktown
Junktown Citizen = Cidadão de Junktown
Junktown Crashhouse = Crash House de Junktown
Junktown Entrance = Entrada de Junktown
Junktown Guard = Guarda de Junktown
Junktown Jail Cell = Cela da Prisão de Junktown
Junktown Peasant = Camponês de Junktown
Junktown Scout = Batedor de Junktown
Knight Larry = Cavaleiro Larry
Knight Paul = Cavaleiro Paul
L.A. Boneyard = Boneyard de L.A.
Ladder = Escada
Large Footprint = Pegada Grande
Library = Biblioteca
Lieutenant = Tenente
Living Quarters = Alojamentos
Lockbox = Cofre
Locker = Armário
Lorenzo's Guard = Guarda de Lorenzo
Loser = Perdedor
Lt.'s Guard = Guarda do Tenente
Mad Scientist = Cientista Louco
Manager's Desk = Mesa do Gerente
Mangled Corpse = Cadáver Mutilado
Manhole = Bueiro
Manhole Cover = Tampa de Bueiro
Map Script = Script de Mapa
Master = Mestre
Master Merchant = Comerciante Mestre
Master's Pet = Animal de Estimação do Mestre
Master's Soldier = Soldado do Mestre
Master's Vault = Refúgio do Mestre
Maxson's Guard = Guarda de Maxson
Medical Cache = Depósito Médico
Medical Lab = Laboratório Médico
Meeting Room = Sala de Reuniões
Merchant = Comerciante
Military Base = Base Militar
Military Base Entrance = Entrada da Base Militar
Modify Reaction = Modificar Reação
Mole Rat = Rato-Toupeira
Mother Deathclaw = Destroçador Mãe
Mountain = Montanha
Mrs. Staple = Sra. Staple
Mutant Guard = Guarda Mutante
Mutated Fruit = Fruta Mutante
Mysterious Stranger = Estranho Misterioso
Necorpolis Storeroom = Depósito de Necropolis
Necropolis Airlock = Eclusa de Necropolis
Necropolis Vault = Refúgio de Necropolis
Newspaper Machine = Máquina de Jornais
Nightkin Sargeant = Sargento Nightkin
Nightkin Scout = Batedor Nightkin
Nightkin Sentry = Sentinela Nightkin
Note = Bilhete
Noxious Fumes = Gases Nocivos
Nuclear Warhead = Ogiva Nuclear
Nuka Cola Machine = Máquina de Nuka-Cola
Nuka Cola Truck = Caminhão da Nuka-Cola
Odd Smell = Cheiro Estranho
Overseer = Supervisor
Pain Field = Campo de Dor
Peasant = Camponês
Power Armor = Armadura Potente
Power Terminal = Terminal de Energia
Praying Child of the Cathedral = Membro da Prole Rezando
Praying Super Mutant = Supermutante Rezando
Prisoner = Prisioneiro
QA Cheat = Trapaça de QA
Radiation Hotspot = Foco de Radiação
Radscorpion = Escorpião Radioativo
Radscorpion Caves = Cavernas dos Escorpiões Radioativos
Raider = Invasor
Raider Guard = Guarda Invasor
Raider Prisoner = Invasor Prisioneiro
Raiders = Invasores
Rat = Rato
Rat Breeding Pit = Fosso de Criação de Ratos
Razlo's Bed = Cama de Razlo
Razlo's Wife = Esposa de Razlo
Refridgerator = Refrigerador
Regulator Guard = Guarda Regulator
Rented Room = Quarto Alugado
Ripper Ganger = Membro dos Rippers
Robobrain = Robomente
Robot = Robô
Rope = Corda
Rough Guard = Guarda Bruto
Roulette Dealer = Crupiê da Roleta
Rug = Tapete
Scout the Crypts = Batedor dos Crypts
Scout the Fools = Batedor dos Fools
Scrapheap = Ferro-Velho
Scrapheap Citizen = Cidadão do Ferro-Velho
Secure Door = Porta de Segurança
Secure door = Porta de Segurança
Secure Safe = Cofre Seguro
Secured Door = Porta de Segurança
Secured lockbox = Cofre Trancado
Sentry Gun = Arma Sentinela
Sentry Robot = Robô Sentinela
Set's Bodyguard = Guarda-costas de Set
Set's Cooler = Refrigerador de Set
Set's Desk = Mesa de Set
Set's Guard = Guarda de Set
Sewers = Esgoto
Shady Sands Citizen = Cidadão de Shady Sands
Shady Sands Cook = Cozinheiro de Shady Sands
Shady Sands Guard = Guarda de Shady Sands
Shady Sands Peasant = Camponês de Shady Sands
Shady Sands Well = Poço de Shady Sands
Shelf = Prateleira
Sherrif Greene = Xerife Greene
Shopkeeper = Lojista
Sign = Placa
Sink = Pia
Sister Francis = Irmã Francis
Skulz Ganger = Gangster dos Skulz
Slot Machine = Caça-Níquel
Slummer = Morador do Cortiço
Spotlights = Holofotes
Staircase = Escada
Stairwell = Escadaria
Storeroom = Depósito
Strange Call Box = Caixa de Chamada Estranha
Strange Holodisk = Holodisco Estranho
Strongbox = Cofre
Stronghold = Fortaleza
Stupid Mutant = Mutante Burro
Sturdy Door = Porta Resistente
Super Mutant = Supermutante
Super Mutant Guard = Guarda Supermutante
Super Mutant Patroller = Patrulheiro Supermutante
Super Mutant Sargeant = Sargento Supermutante
Super Mutant Scout = Batedor Supermutante
Super Mutant Sentry = Sentinela Supermutante
Super Mutant Senty = Sentinela Supermutante
Super Mutant Soldier = Soldado Supermutante
Surf = Ondas
Table = Mesa
Temporary Place = Lugar Temporário
The Glow = O Glow
The Hub = O Hub
Thinker Super Mutant = Supermutante Pensador
Thug = Bandido
Toggle Switch = Interruptor
Town Map = Mapa da Cidade
Toxic sludge = Lodo Tóxico
Trophy = Troféu
Undergrounder = Morador do Subsolo
Undergrounder Lookout = Vigia do Subsolo
Unusual Call Box = Caixa de Chamada Incomum
Unusual skeleton = Esqueleto Incomum
Upset Vault 13 Citizen = Cidadão Chateado do Refúgio 13
Used Car Lot = Loja de Carros Usados
Used Car Salesman = Vendedor de Carros Usados
Vats = Tanques
Vault 13 = Refúgio 13
Vault 13 Airlock = Eclusa do Refúgio 13
Vault 13 Central Core = Núcleo Central do Refúgio 13
Vault 13 Citizen = Cidadão do Refúgio 13
Vault 13 Door = Porta do Refúgio 13
Vault 13 Library Computer = Computador da Biblioteca do Refúgio 13
Vault 13 Medic = Médico do Refúgio 13
Vault 13 Medical Lab = Laboratório Médico do Refúgio 13
Vault 13 Meeting Room = Sala de Reuniões do Refúgio 13
Vault 13 Monitor = Monitor do Refúgio 13
Vault 13 Officer = Oficial do Refúgio 13
Vault 13 Operations Room = Sala de Operações do Refúgio 13
Vault 13 Storage = Depósito do Refúgio 13
Vault 15 = Refúgio 15
Vault 15 Entrance = Entrada do Refúgio 15
Vault Data Holodisk = Holodisco de Dados do Refúgio
Vautl 13 Security Room = Sala de Segurança do Refúgio 13
Very Secure Door = Porta de Alta Segurança
Very Solid Door = Porta Muito Sólida
Vree's Guard = Guarda de Vree
Vree's Scribe = Escriba de Vree
Wall = Parede
Wares For Sale = Mercadorias à Venda
Warning = Aviso
Water Computer = Computador da Água
Water Merchant Guard = Guarda dos Water Merchants
Water Merchant Trader = Comerciante dos Water Merchants
Water Merchants Trader = Comerciante dos Water Merchants
Water Pump = Bomba d'Água
Water Ration Guard = Guarda da Ração de Água
Water Rations Storage Box = Caixa de Ração de Água
Water Thief = Ladrão de Água
Watershed = Reservatório de Água
Weapons Systems Armed = Sistemas de Armas Armados
Woman Prisoner = Prisioneira
Work Table = Bancada
Your Living Quarters = Seu Alojamento
Your Roommate = Colega de Quarto
```

---

## 12. Fonte e lacunas

Fonte oficial: texto PT-BR extraído do pacote de localização do Fallout 76 ("SeventySix - Localization.ba2"; mesma terminologia do Fallout 4), pares EN/PT guardados fora do repositório, consultável por `pipeline/termo_oficial.py`. Termos do Fallout 1 sem equivalente no FO4/76 (a maior parte de nomes de facções do FO1, vantagens, traços, interface do menu) ficam [SEM OFICIAL]. Lacuna anotada: a oficial não tem "Followers of the Apocalypse", "Children of the Cathedral", "the Master", "Citadel", "Steel Plague", "Centaur".
