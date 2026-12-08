"""Gera dublagem/<pasta>/falas.json a partir do texto final (traducao/trabalho/DIALOG/<ARQ>.MSG.json).

Uso: python pipeline/falas_do_msg.py [<pasta> ...]     (sem argumento: todos de PERSONAGENS)
- uma fala por som (texto da primeira ocorrência, ordem do arquivo);
- números por extenso; rubricas "[Gizmo ri.]" saem do texto e vão para o estilo;
- o estilo de uma fala já existente no falas.json antigo (mesmo som) é mantido.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# pasta -> arquivo DIALOG
PERSONAGENS = {
    'overseer': 'OVER', 'aradesh': 'ARADESH', 'tandi': 'TANDI', 'killian': 'KILLIAN', 'gizmo': 'GIZMO',
    'butch': 'BUTCH', 'decker': 'DECKER', 'loxley': 'LOXLEY', 'harold': 'HAROLD', 'set': 'SET', 'harry': 'HARRY',
    'cabbot': 'CABBOT', 'rhombus': 'RHOMBUS', 'vree': 'VREE', 'maxson': 'MAXSON', 'nicole': 'NICOLE',
    'lieutenant': 'LT', 'jain': 'JAIN', 'laura': 'LAURA', 'morpheus': 'MORPH', 'master': 'MASTER',
}

U = ['zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze',
     'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove']
D = ['', '', 'vinte', 'trinta', 'quarenta', 'cinquenta', 'sessenta', 'setenta', 'oitenta', 'noventa']
C = ['', 'cento', 'duzentos', 'trezentos', 'quatrocentos', 'quinhentos', 'seiscentos', 'setecentos', 'oitocentos', 'novecentos']


def extenso(n):
    if n < 20:
        return U[n]
    if n < 100:
        return D[n // 10] + ('' if n % 10 == 0 else ' e ' + U[n % 10])
    if n == 100:
        return 'cem'
    if n < 1000:
        return C[n // 100] + ('' if n % 100 == 0 else ' e ' + extenso(n % 100))
    if n < 1_000_000:
        m, r = divmod(n, 1000)
        cab = 'mil' if m == 1 else extenso(m) + ' mil'
        if r == 0:
            return cab
        return cab + (' e ' if r < 100 or r % 100 == 0 else ' ') + extenso(r)
    if n < 1_000_000_000:
        m, r = divmod(n, 1_000_000)
        cab = ('um milhão' if m == 1 else extenso(m) + ' milhões')
        return cab if r == 0 else cab + (' e ' if r < 1000 else ' ') + extenso(r)
    return str(n)


def numeros(t):
    t = re.sub(r'(\d+)%', lambda m: extenso(int(m.group(1))) + ' por cento', t)
    t = re.sub(r'(?<![\w.])(\d{1,3}(?:\.\d{3})+|\d+)(?![\w])', lambda m: extenso(int(m.group(1).replace('.', ''))), t)
    return t


def adaptar(pt):
    rub = list(dict.fromkeys(r.strip(' .') for r in re.findall(r'\[([^\]]*)\]', pt)))
    t = re.sub(r'\s*\[[^\]]*\]\s*', ' ', pt)
    t = numeros(re.sub(r'\s+', ' ', t)).strip()
    return t, rub


def video_overseer():
    """Fala do Supervisor no vídeo OVRINTRO (legendas), em blocos de 2 frases: vai no mesmo pedido do diálogo."""
    ents = json.load(open(RAIZ / 'traducao' / 'trabalho' / 'CUTS' / 'OVRINTRO.SVE.json', encoding='utf8'))['entradas']
    tudo = adaptar(' '.join(e['pt'].strip() for e in ents if e['pt'].strip()))[0]
    frases = re.split(r'(?<=[.!?])\s+', tudo)
    return [{'som': f'OVRINTRO_{i // 2 + 1}', 'estilo': 'recado do vídeo de abertura: sério, contido e urgente',
             'texto': ' '.join(frases[i:i + 2])} for i in range(0, len(frases), 2)]


def gerar_narrador():
    """Abertura e finais num falas.json só: um pedido por voz."""
    base = RAIZ / 'dublagem' / 'narrador'
    # abertura: roteiro em intro/blocos.json (alinhado às legendas do INTRO.MVE); som = bloco + ordem (A1, A2...)
    blocos = json.load(open(base / 'intro' / 'blocos.json', encoding='utf8'))['blocos']
    intro = [{'som': f"{bl['id']}{i + 1}", 'estilo': f['estilo'], 'texto': adaptar(f['texto'])[0]}
             for bl in blocos for i, f in enumerate(bl['falas'])]
    json.dump({'_nota': 'Gerado de blocos.json (abertura, INTRO.MVE) por falas_do_msg.py.', 'falas': intro},
              open(base / 'intro' / 'falas.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    falas = [x for p in ('intro', 'finais') for x in json.load(open(base / p / 'falas.json', encoding='utf8'))['falas']]
    json.dump({'_nota': 'Abertura (intro/) + finais (finais/), gravados num pedido só.', 'falas': falas},
              open(base / 'falas.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'narrador: {len(falas)} falas, {sum(len(x["texto"].split()) for x in falas)} palavras')


def gerar(pasta):
    arq = PERSONAGENS[pasta]
    ents = json.load(open(RAIZ / 'traducao' / 'trabalho' / 'DIALOG' / f'{arq}.MSG.json', encoding='utf8'))['entradas']
    destino = RAIZ / 'dublagem' / pasta / 'falas.json'
    antigo = {}
    if destino.exists():
        antigo = {x['som'].upper(): x.get('estilo', '').split('; incluir de forma audível:')[0].split('; comece dizendo a palavra')[0] for x in json.load(open(destino, encoding='utf8'))['falas']}
    falas, vistos = [], set()
    for e in ents:
        som = e['som'].strip()
        if not som or som.upper() in vistos or not e['pt'].strip():
            continue
        vistos.add(som.upper())
        texto, rub = adaptar(e['pt'])
        if not re.search(r'\w', texto):
            continue
        estilo = antigo.get(som.upper()) or 'conforme o sentido e a emoção da fala'
        if rub:
            estilo += '; incluir de forma audível: ' + '; '.join(rub)
        if re.match(r'(?i)n[ãa]o\b', texto):  # o TTS às vezes engole o "Não" inicial (ARA_1B, HROLD54)
            estilo += "; comece dizendo a palavra 'Não' com clareza, sem omiti-la"
        falas.append({'som': som, 'estilo': estilo, 'texto': texto})
    if pasta == 'overseer':
        falas = video_overseer() + falas
    destino.parent.mkdir(parents=True, exist_ok=True)
    json.dump({'_nota': f'Gerado de traducao/trabalho/DIALOG/{arq}.MSG.json por pipeline/falas_do_msg.py. '
                        "'som' = arquivo em SOUND/SPEECH/<pasta do jogo>/<som>.ACM.", 'falas': falas},
              open(destino, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'{pasta}: {len(falas)} falas, {sum(len(x["texto"].split()) for x in falas)} palavras')


if __name__ == '__main__':
    for p in (sys.argv[1:] or ['narrador', *PERSONAGENS]):
        gerar_narrador() if p == 'narrador' else gerar(p)
