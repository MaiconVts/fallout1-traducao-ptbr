"""Retranscreve os buracos achados por buracos_asr.py e remenda o bruto.asr.json de cada voz.

Uso (Python com faster-whisper, HF_HUB_OFFLINE=1; ffmpeg no PATH):
  python pipeline/remendar_asr.py <arquivo com a saída do buracos_asr.py>
Cada linha "voz ini-fim s ..." vira uma retranscrição de [ini-1, fim+1]; as palavras novas dentro do buraco
entram no .asr.json (as de fora ficam como estavam). Imprime o que entrou em cada buraco.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from faster_whisper import WhisperModel

DUB = Path(__file__).resolve().parent.parent / 'dublagem'


def main():
    m = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=8)
    linhas = Path(sys.argv[1]).read_text(encoding='utf8').splitlines()
    for ln in linhas:
        g = re.match(r'\s*(\w+)\s+([\d.]+)-\s*([\d.]+) s', ln)
        if not g:
            continue
        voz, a, b = g[1], float(g[2]), float(g[3])
        ini = max(a - 1.0, 0)
        tmp = Path(tempfile.gettempdir()) / f'remendo-{voz}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ini), '-t', str(b + 1.0 - ini), '-i',
                        str(DUB / voz / 'bruto.wav'), '-ar', '16000', '-ac', '1', str(tmp)], check=True)
        segs, _ = m.transcribe(str(tmp), language='pt', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
        novas = [[w.word, round(w.start + ini, 2), round(w.end + ini, 2)] for s in segs for w in s.words]
        dentro = [w for w in novas if w[1] >= a - 0.05 and w[2] <= b + 0.05]
        arq = DUB / voz / 'bruto.asr.json'
        A = json.load(open(arq, encoding='utf8'))
        if dentro:
            A = [w for w in A if w[2] <= a + 0.05] + dentro + [w for w in A if w[1] >= b - 0.05]
            A.sort(key=lambda w: w[1])
            json.dump(A, open(arq, 'w', encoding='utf8'), ensure_ascii=False)
        print(f'{voz:11} {a:7.1f}-{b:7.1f}: {" ".join(w[0].strip() for w in dentro) or "(nada: respiração ou ruído)"}', flush=True)


if __name__ == '__main__':
    main()
