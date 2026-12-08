"""Peças comuns do pipeline: caminhos, tokenização, codificador .ACM.

Receita e medições em docs/pipeline-tecnico.md.
"""
import json
import math
import os
import re
import struct
import subprocess
import unicodedata
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
DUBLAGEM = REPO / 'dublagem'
JOGO = Path(os.environ.get('FALLOUT_DIR', 'C:/Program Files (x86)/Steam/steamapps/common/Fallout'))
FALA_JOGO = JOGO / 'DATA' / 'SOUND' / 'SPEECH'

NEGACOES = {'nao', 'nunca', 'nem', 'nada', 'ninguem', 'sem', 'jamais', 'nenhum', 'nenhuma'}


def ler_json(p):
    return json.load(open(p, encoding='utf8'))


def gravar_json(obj, p):
    with open(p, 'w', encoding='utf8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def toks(texto):
    """Minúsculas, sem acento, partido em tudo que não for [a-z0-9]."""
    w = unicodedata.normalize('NFKD', texto.lower())
    w = ''.join(c for c in w if not unicodedata.combining(c))
    return [t for t in re.split(r'[^a-z0-9]+', w) if t]


# ---------- .ACM ----------
class BW:
    """Escrita de bits, LSB primeiro."""

    def __init__(self):
        self.buf = bytearray(); self.acc = 0; self.n = 0

    def w(self, v, c):
        self.acc |= (v & ((1 << c) - 1)) << self.n; self.n += c
        while self.n >= 8:
            self.buf.append(self.acc & 255); self.acc >>= 8; self.n -= 8

    def fim(self):
        if self.n:
            self.buf.append(self.acc & 255)
        return bytes(self.buf)


def acm(pcm, R=256, B=7):
    """pcm: np.array int mono 22050 Hz. Devolve (bytes do arquivo, sinal esperado na decodificação)."""
    n = len(pcm); hdr = struct.pack('<IiHHH', 0x01032897, n, 2, 22050, 0 | (R << 4))
    bw = BW(); pad = np.concatenate([pcm.astype(int), np.zeros((-n) % R, int)]); rec = []; lim = (1 << (B - 1)) - 1
    for b in range(0, len(pad), R):
        blk = pad[b:b + R]; ma = int(np.abs(blk).max())
        val = math.ceil(ma / lim) if ma > lim else 1
        q = np.clip(np.round(blk / val), max(-(lim + 1), -(32768 // val)), min(lim, 32767 // val)).astype(int)
        mx = max(int(-q.min()), int(q.max()) + 1, 1); pr = max(3, math.ceil(math.log2(mx))); bits = pr + 1
        bw.w(pr, 4); bw.w(val, 16)
        if not q.any():
            bw.w(0, 5)
        else:
            bw.w(bits, 5); base = 1 << (bits - 1)
            for v in q:
                bw.w(int(v) + base, bits)
        rec.append(q * val)
    return hdr + bw.fim(), np.concatenate(rec)[:n]


def preparar_fala(seg, sr):
    """Trecho float (amostras int16) em sr -> PCM int 22050 pronto para codificar."""
    nz = np.where(np.abs(seg) > 300)[0]
    if len(nz):
        seg = seg[max(nz[0] - int(.06 * sr), 0):nz[-1] + int(.06 * sr)]
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-',
                        '-af', 'aresample=22050:resampler=soxr', '-f', 's16le', '-'],
                       input=np.clip(seg, -32768, 32767).astype('<i2').tobytes(), capture_output=True, check=True).stdout
    pc = np.frombuffer(p, '<i2').astype(float); f = min(110, len(pc) // 2)
    if f:
        pc[:f] *= np.linspace(0, 1, f); pc[-f:] *= np.linspace(1, 0, f)
    return np.round(pc).astype(int)


def decodificar(caminho):
    d = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', str(caminho), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(d, '<i2').astype(int)


def codificar_e_conferir(pc, destino):
    """Grava o .ACM e confere no ffmpeg. Devolve (ok, snr_db, segundos)."""
    data, rec = acm(pc)
    Path(destino).write_bytes(data)
    dec = decodificar(destino); m = min(len(dec), len(rec))
    ok = m >= len(rec) - 1 and np.array_equal(dec[:m], rec[:m])
    snr = 10 * math.log10((pc.astype(float) ** 2).sum() / max(((pc - rec) ** 2).sum(), 1))
    return bool(ok), snr, len(pc) / 22050


def ler_wav(caminho):
    import wave
    w = wave.open(str(caminho))
    assert w.getnchannels() == 1 and w.getsampwidth() == 2, 'esperado WAV mono 16 bits'
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float), w.getframerate()


# ---------- alinhamento texto x ASR ----------
def alinhar(asr, linhas):
    """asr: [[palavra, ini, fim]]; linhas: [(som, texto)].
    Devolve (A, first, last, acerto, faltando): A = [(token, ini, fim)], first/last = índice em A
    da primeira/última palavra casada de cada fala, acerto por fala e tokens do texto não ouvidos."""
    import difflib
    A = [(t, a[1], a[2]) for a in asr for t in toks(a[0])]
    tw = []; own = []
    for i, (_, t) in enumerate(linhas):
        for p in toks(t):
            tw.append(p); own.append(i)
    mt = [None] * len(tw)
    for a, b, n in difflib.SequenceMatcher(None, tw, [x[0] for x in A], autojunk=False).get_matching_blocks():
        for k in range(n):
            mt[a + k] = b + k
    L = len(linhas); first = [None] * L; last = [None] * L; hit = [0] * L; tot = [0] * L; falt = [[] for _ in range(L)]
    for j, i in enumerate(own):
        tot[i] += 1
        if mt[j] is None:
            falt[i].append(tw[j])
        else:
            hit[i] += 1
            if first[i] is None:
                first[i] = mt[j]
            last[i] = mt[j]
    return A, first, last, [hit[i] / max(tot[i], 1) for i in range(L)], falt


def suspeita(faltando):
    """Regra da auditoria: negação faltando ou 3+ palavras faltando."""
    return bool(NEGACOES & set(faltando)) or len(faltando) >= 3
