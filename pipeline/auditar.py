"""Auditoria de palavras faltando: retranscreve cada .ACM isolado e compara com o texto.

Uso (Python com faster-whisper, HF_HUB_OFFLINE=1):
  python pipeline/auditar.py --falas dublagem/aradesh/falas.json --acm dublagem/aradesh/acm [--sons ARA_1B,ARA_2]
Saída: falas suspeitas (negação faltando ou 3+ palavras faltando). Nomes em inglês ("Shady Sands", "Vault")
saem errados no ASR e não são defeito: conferir à mão o que sobrar. Código de saída 1 se houver suspeita.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import alinhar, decodificar, ler_json, suspeita


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--falas', required=True); ap.add_argument('--acm', required=True); ap.add_argument('--sons')
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--so-jogo', action='store_true', help='só as falas que têm .ACM (pula as dos vídeos)')
    a = ap.parse_args()
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    m = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=a.threads)
    falas = ler_json(a.falas)['falas']
    if a.sons:
        quero = {s.strip().upper() for s in a.sons.split(',')}
        falas = [f for f in falas if f['som'].upper() in quero]
    if a.so_jogo:
        falas = [f for f in falas if (Path(a.acm) / (f['som'].upper()[:8] + '.ACM')).exists()]
    ruins = 0
    for f in falas:
        x = resample_poly(decodificar(Path(a.acm) / (f['som'].upper()[:8] + '.ACM')).astype(np.float32) / 32768, 320, 441)
        segs, _ = m.transcribe(x, language='pt', beam_size=5, condition_on_previous_text=False)
        ouvido = ' '.join(s.text.strip() for s in segs)
        _, _, _, acerto, falt = alinhar([[ouvido, 0, 0]], [(f['som'], f['texto'])])
        marca = 'SUSPEITA' if suspeita(falt[0]) else 'ok'
        ruins += marca != 'ok'
        print(f'{marca:8} {f["som"]:10} acerto {acerto[0]:.2f} faltando: {" ".join(falt[0]) or "-"}')
        if marca != 'ok':
            print(f'         texto:  {f["texto"]}\n         ouvido: {ouvido}')
    print(f'{len(falas)} falas, {ruins} suspeitas')
    sys.exit(1 if ruins else 0)


if __name__ == '__main__':
    main()
