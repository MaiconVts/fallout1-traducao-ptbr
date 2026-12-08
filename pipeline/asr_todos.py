"""Roda pipeline/asr.py em todas as vozes (dublagem/<voz>/bruto.wav -> bruto.asr.json), N em paralelo.

Uso: python pipeline/asr_todos.py [--paralelo 4] [--threads 4]
Usa o Python indicado em PY_ASR (com faster-whisper), com HF_HUB_OFFLINE=1. Pula o que já tem .asr.json mais novo que o .wav.
"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VS = Path(os.environ.get('PY_ASR', sys.executable))  # Python com faster-whisper


def arg(n, p):
    return int(sys.argv[sys.argv.index(n) + 1]) if n in sys.argv else p


def um(wav):
    out = wav.with_suffix('.asr.json')
    if out.exists() and out.stat().st_mtime > wav.stat().st_mtime:
        return f'{wav.parent.name}: já feito'
    t = time.time()
    r = subprocess.run([str(VS), str(RAIZ / 'pipeline' / 'asr.py'), str(wav), str(out), str(arg('--threads', 4))],
                       capture_output=True, text=True, env=dict(os.environ, HF_HUB_OFFLINE='1', PYTHONIOENCODING='utf-8'))
    return f'{wav.parent.name}: {"ok" if r.returncode == 0 else "ERRO " + r.stderr[-300:]} ({time.time() - t:.0f} s)'


wavs = sorted((RAIZ / 'dublagem').glob('*/bruto.wav'), key=lambda p: -p.stat().st_size)
with ThreadPoolExecutor(arg('--paralelo', 4)) as ex:
    for msg in ex.map(um, wavs):
        print(msg, flush=True)
