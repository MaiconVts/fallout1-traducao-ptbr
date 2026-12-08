"""Ponte entre os .msg do jogo e o JSON de trabalho da tradução.

O tradutor só preenche "pt". O .msg final é remontado a partir do arquivo inglês original,
trocando apenas o texto de cada entrada: números, som, chaves, comentários e quebras de linha
ficam idênticos por construção.

Uso:
  python pipeline/msg_json.py extrair <REL> [<REL> ...]   # REL: DIALOG/ARADESH.MSG, GAME/SKILL.MSG, CUTS/INTRO.SVE
      -> traducao/trabalho/<REL>.json (não sobrescreve se já existir, salvo --forcar)
  python pipeline/msg_json.py montar [<REL> ...] [--todos]
      -> traducao/saida/<REL> em cp1252 (falha se faltar "pt" ou houver caractere fora de cp1252)
  python pipeline/msg_json.py estado            # quantos arquivos/entradas traduzidos

Formato do JSON: {"arquivo": REL, "entradas": [{"i": índice, "n": número, "som": ..., "en": ..., "pt": ...}]}
"pt" vazio = não traduzido. Entrada com "en" vazio pode ficar com "pt" vazio.
Em CUTS (.SVE/.TXT, linhas "quadro:texto"), "som" guarda o quadro.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INGLES = RAIZ / 'extraido' / 'TEXT' / 'ENGLISH'
TRABALHO = RAIZ / 'traducao' / 'trabalho'
SAIDA = RAIZ / 'traducao' / 'saida'


def ler_en(rel):
    return (INGLES / rel).read_bytes().decode('cp1252')


def achar_textos(s, rel):
    """Devolve [(n, som, ini, fim)] com ini/fim = posição do texto (3º grupo) em s."""
    out = []
    if rel.upper().startswith('CUTS/'):
        pos = 0
        for linha in s.splitlines(keepends=True):
            m = re.match(r'\s*(\d+)\s*:(.*?)(\r?\n)?$', linha, re.S)
            if m:
                out.append((int(m.group(1)), m.group(1), pos + m.start(2), pos + m.end(2)))
            pos += len(linha)
        return out
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c == '#' or s.startswith('//', i):
            k = s.find('\n', i); i = n if k < 0 else k
        elif c == '{':
            grupos = []; j = i
            for _ in range(3):
                while j < n and s[j] in ' \t\r\n':
                    j += 1
                if j >= n or s[j] != '{':
                    raise ValueError(f'{rel}: entrada incompleta perto da posição {i}')
                k = s.index('}', j)
                grupos.append((j + 1, k)); j = k + 1
            num = s[grupos[0][0]:grupos[0][1]].strip()
            out.append((int(num), s[grupos[1][0]:grupos[1][1]], grupos[2][0], grupos[2][1]))
            i = j
        else:
            i += 1
    return out


def extrair(rel, forcar=False):
    dest = TRABALHO / (rel + '.json')
    if dest.exists() and not forcar:
        print(f'já existe: {dest}'); return
    s = ler_en(rel)
    ents = [{'i': k, 'n': n, 'som': som, 'en': s[a:b], 'pt': ''} for k, (n, som, a, b) in enumerate(achar_textos(s, rel))]
    dest.parent.mkdir(parents=True, exist_ok=True)
    json.dump({'arquivo': rel, 'entradas': ents}, open(dest, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'{rel}: {len(ents)} entradas -> {dest}')


def montar(rel):
    s = ler_en(rel)
    pos = achar_textos(s, rel)
    d = json.load(open(TRABALHO / (rel + '.json'), encoding='utf8'))
    ents = d['entradas']
    erros = []
    if len(ents) != len(pos):
        erros.append(f'{len(ents)} entradas no JSON, {len(pos)} no inglês')
    else:
        for e, (n, som, a, b) in zip(ents, pos):
            if e['n'] != n or e['som'] != som:
                erros.append(f'entrada {e["i"]}: número/som mudou ({e["n"]}/{e["som"]} vs {n}/{som})')
            if not e['pt'].strip() and s[a:b].strip():
                erros.append(f'fala {n}: sem tradução')
            if '{' in e['pt'] or '}' in e['pt']:
                erros.append(f'fala {n}: chave no texto')
            if rel.upper().startswith('CUTS/') and '\n' in e['pt']:
                erros.append(f'quadro {n}: quebra de linha')
            for ch in set(e['pt']):
                try:
                    ch.encode('cp1252')
                except UnicodeEncodeError:
                    erros.append(f'fala {n}: caractere fora de cp1252 {ch!r}')
    if erros:
        print(f'ERRO {rel}:\n  ' + '\n  '.join(erros[:30])); return False
    partes = []; ult = 0
    for e, (_, _, a, b) in zip(ents, pos):
        partes += [s[ult:a], e['pt'] if e['pt'].strip() or s[a:b].strip() else s[a:b]]; ult = b
    partes.append(s[ult:])
    dest = SAIDA / rel; dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(''.join(partes).encode('cp1252'))
    return True


def todos_json():
    return sorted(str(p.relative_to(TRABALHO)).replace('\\', '/')[:-5] for p in TRABALHO.rglob('*.json'))


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd, args = a[0], [x for x in a[1:] if not x.startswith('--')]
    if cmd == 'extrair':
        for r in args:
            extrair(r, '--forcar' in a)
    elif cmd == 'montar':
        rels = todos_json() if '--todos' in a else args
        ok = sum(montar(r) for r in rels)
        print(f'{ok}/{len(rels)} montados em {SAIDA}')
        sys.exit(0 if ok == len(rels) else 1)
    elif cmd == 'estado':
        tot = feitos = arqs = prontos = 0
        for r in todos_json():
            ents = json.load(open(TRABALHO / (r + '.json'), encoding='utf8'))['entradas']
            f = sum(1 for e in ents if e['pt'].strip() or not e['en'].strip())
            tot += len(ents); feitos += f; arqs += 1; prontos += f == len(ents)
        print(f'{prontos}/{arqs} arquivos completos; {feitos}/{tot} entradas')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
