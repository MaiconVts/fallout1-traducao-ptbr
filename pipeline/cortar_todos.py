"""Corta todas as vozes em falas, codifica .ACM e audita, sem instalar no jogo.

Uso: python pipeline/cortar_todos.py [--so voz1,voz2] [--sem-auditar] [--paralelo 4]
Para cada voz: cortar.py (processado.wav + bruto.asr.json) -> dublagem/<voz>/acm/; tira as falas que só
existem nos vídeos (A*/B*/C* da abertura e OVRINTRO_*), que vão para o remix do .MVE; depois auditar.py.
Relatórios em dublagem/<voz>/corte.txt e auditoria.txt; resumo em dublagem/conferencia.md.
"""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DUB = RAIZ / 'dublagem'
COMFY = Path(os.environ.get('PY_AUDIO', sys.executable))  # Python com numpy e torch
VS = Path(os.environ.get('PY_ASR', sys.executable))  # Python com faster-whisper
PASTA = {'aradesh': 'ARDSH', 'tandi': 'TANDI', 'killian': 'KILLN', 'gizmo': 'GIZMO', 'harold': 'HARLD', 'set': 'SETTT',
         'harry': 'HARRY', 'decker': 'DEKKR', 'butch': 'BUTCH', 'loxley': 'LOXLY', 'jain': 'JAINN', 'laura': 'LAURA',
         'morpheus': 'MORPH', 'nicole': 'NICOL', 'cabbot': 'CABBT', 'rhombus': 'RHOMB', 'vree': 'VVREE', 'maxson': 'MAXSN',
         'overseer': 'OVRSR', 'lieutenant': 'LIEUT', 'master': 'MASTR', 'narrador': 'NARRATOR'}
SO_VIDEO = re.compile(r'^(OVRINTRO(_\d+)?|[ABC]\d+)$', re.I)  # OVRINTRO_3 em 8.3 vira OVRINTRO
ENV = dict(os.environ, PYTHONIOENCODING='utf-8', HF_HUB_OFFLINE='1')


def arg(n, p):
    return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else p


def uma(voz):
    d = DUB / voz
    r = subprocess.run([str(COMFY), str(RAIZ / 'pipeline' / 'cortar.py'), '--wav', str(d / 'processado.wav'),
                        '--asr', str(d / 'bruto.asr.json'), '--falas', str(d / 'falas.json'), '--pasta', PASTA[voz],
                        '--acm', str(d / 'acm'), '--chave', voz, '--sem-instalar', '--sem-gravar-cortes'],
                       capture_output=True, text=True, encoding='utf8', errors='replace', env=ENV)
    (d / 'corte.txt').write_text(r.stdout + r.stderr, encoding='utf8')
    if r.returncode:
        return voz, 'ERRO no corte', r.stderr[-400:]
    for f in (d / 'acm').glob('*.ACM'):
        if SO_VIDEO.match(f.stem):
            f.unlink()
    linha = r.stdout.splitlines()[0] if r.stdout else ''
    if '--sem-auditar' in sys.argv:
        return voz, linha, ''
    a = subprocess.run([str(VS), str(RAIZ / 'pipeline' / 'auditar.py'), '--falas', str(d / 'falas.json'), '--acm', str(d / 'acm'),
                        '--threads', '4', '--so-jogo'],
                       capture_output=True, text=True, encoding='utf8', errors='replace', env=ENV)
    (d / 'auditoria.txt').write_text(a.stdout + a.stderr, encoding='utf8')
    fim = a.stdout.strip().splitlines()[-1] if a.stdout.strip() else 'ERRO na auditoria: ' + a.stderr[-300:]
    return voz, linha, fim


def main():
    vozes = arg('--so', ','.join(sorted(PASTA))).split(',')
    with ThreadPoolExecutor(int(arg('--paralelo', 4))) as ex:
        res = list(ex.map(uma, vozes))
    md = ['# Conferência das vozes cortadas', '', '| Voz | Corte | Auditoria |', '|---|---|---|']
    for v, c, a in res:
        print(f'{v}: {c} | {a}', flush=True)
        md.append(f'| {v} | {c.replace("|", "/")} | {a} |')
    if '--so' not in sys.argv:
        (DUB / 'conferencia.md').write_text('\n'.join(md) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
