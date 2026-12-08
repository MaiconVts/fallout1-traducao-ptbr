"""Acha trechos com voz que o ASR do arquivo inteiro pulou (buraco entre palavras com energia de fala).

Uso (Python com numpy): python pipeline/buracos_asr.py [voz ...]
Buraco = intervalo > 2 s entre palavras do bruto.asr.json com mais de 0,6 s acima de -30 dB do pico de fala.
Remédio: retranscrever o trecho e remendar o .asr.json, depois cortar de novo (ver docs/pipeline-tecnico.md).
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

DUB = Path(__file__).resolve().parent.parent / 'dublagem'


def buracos(voz, minimo=2.0):
    A = json.load(open(DUB / voz / 'bruto.asr.json', encoding='utf8'))
    w = wave.open(str(DUB / voz / 'bruto.wav')); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)
    fr = int(sr * 0.05)
    db = 20 * np.log10(np.sqrt((x[:len(x) // fr * fr].reshape(-1, fr) ** 2).mean(1)) + 1)
    ref = np.percentile(db, 95)
    achados = []
    for a, b in zip(A, A[1:]):
        if b[1] - a[2] > minimo:
            seg = db[int(a[2] / 0.05):int(b[1] / 0.05)]
            fala = (seg > ref - 30).sum() * 0.05
            if fala > 0.6:
                achados.append((round(a[2], 1), round(b[1], 1), round(fala, 1), a[0].strip(), b[0].strip()))
    return achados


if __name__ == '__main__':
    vozes = sys.argv[1:] or sorted(p.parent.name for p in DUB.glob('*/bruto.asr.json'))
    for v in vozes:
        for ini, fim, fala, antes, depois in buracos(v):
            print(f'{v:11} {ini:7.1f}-{fim:7.1f} s  {fala:4.1f} s de voz sem texto  (entre "{antes}" e "{depois}")')
