"""Consulta a tradução oficial PT-BR da Bethesda (Fallout 76, mesma terminologia do Fallout 4).

Fonte: en-ptbr.json, pares inglês -> português tirados do "SeventySix - Localization.ba2" (conteúdo da
Bethesda, fora deste repositório). Procurado, nesta ordem, em: variável FO76_PARES, extraido/fo76/ e
../fallout1-ptbr-site/fontes/fallout76/ (onde ficam os arquivos e os scripts que os recriam).

Uso:
  python pipeline/termo_oficial.py "Power Armor" "Deathclaw"      # nomes exatos (e variações de caixa)
  python pipeline/termo_oficial.py --contem "wasteland" [--max 15]  # frases que contêm o termo, com a versão PT
"""
import argparse
import collections
import json
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CANDIDATOS = [Path(os.environ['FO76_PARES'])] if os.environ.get('FO76_PARES') else []
CANDIDATOS += [RAIZ / 'extraido' / 'fo76' / 'en-ptbr.json',
               RAIZ.parent / 'fallout1-ptbr-site' / 'fontes' / 'fallout76' / 'en-ptbr.json']
ARQ = next((c for c in CANDIDATOS if c.exists()), CANDIDATOS[-1])


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('termos', nargs='*'); ap.add_argument('--contem'); ap.add_argument('--max', type=int, default=12)
    a = ap.parse_args()
    par = json.load(open(ARQ, encoding='utf8'))
    todos = [p for k in ('strings', 'dlstrings', 'ilstrings') for p in par[k]]
    if a.termos:
        idx = collections.defaultdict(collections.Counter)
        for en, pt in par['strings']:
            if len(en) <= 60:
                idx[en.strip().lower()][pt.strip()] += 1
        for t in a.termos:
            c = idx.get(t.lower())
            print(f'{t} -> ' + (', '.join(f'{p} ({n}x)' for p, n in c.most_common(4)) if c else 'não achado como nome; tente --contem'))
    if a.contem:
        alvo = a.contem.lower(); n = 0; vistos = set()
        for en, pt in todos:
            if alvo in en.lower() and en not in vistos and len(en) < 300:
                vistos.add(en); n += 1
                print(f'EN: {en}\nPT: {pt}\n')
                if n >= a.max:
                    break
        if not n:
            print('nada encontrado')


if __name__ == '__main__':
    main()
