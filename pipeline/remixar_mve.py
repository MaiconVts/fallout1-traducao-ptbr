"""Remixa a trilha de um .MVE do jogo com a voz nova (PT-BR), sincronizada com as legendas.

Uso (Python com numpy, torch e demucs; DEMUCS_SITE aponta outro site-packages, se preciso):
  python pipeline/remixar_mve.py separar  intro|ovrintro   # Demucs na GPU -> voz-en / fundo (cache em dublagem/videos/trabalho)
  python pipeline/remixar_mve.py montar   intro|ovrintro   # posiciona as falas, mixa e recodifica o DPCM no lugar
  python pipeline/remixar_mve.py estrutura intro|ovrintro  # confere que so os bytes de audio mudaram
Saida: dublagem/videos/INTRO.MVE e OVRINTRO.MVE (+ trabalho/*.json com o plano de sincronia). Nao instala no jogo.

Formato (docs/pipeline-tecnico.md, "Videos .MVE"): blocos <HH (tamanho, tipo), opcodes <HBB (tamanho, tipo, versao);
opcode 8 = audio (seq, mask, slen; 2 preditores int16 + bytes DPCM Interplay), so mask&1; opcode 9 = silencio.
"""
import bisect
import json
import os
import struct
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import DUBLAGEM, REPO, alinhar, ler_json, preparar_fala, toks

SR = 22050
QPS = 125000 / 8341                      # quadros de video por segundo (timer 8341 x 8 no cabecalho)
VIDEOS = DUBLAGEM / 'videos'
TRAB = VIDEOS / 'trabalho'
SP_VS = os.environ.get('DEMUCS_SITE', '')  # site-packages extra onde o demucs está instalado, se for outro ambiente

POS = (list(range(44)) + [47, 51, 56, 61, 66, 72, 79, 86, 94, 102, 112, 122, 133, 145, 158, 173, 189, 206, 225, 245, 267,
       292, 318, 348, 379, 414, 452, 493, 538, 587, 640, 699, 763, 832, 908, 991, 1081, 1180, 1288, 1405, 1534, 1673,
       1826, 1993, 2175, 2373, 2590, 2826, 3084, 3365, 3672, 4008, 4373, 4772, 5208, 5683, 6202, 6767, 7385, 8059, 8794,
       9597, 10472, 11428, 12471, 13609, 14851, 16206, 17685, 19298, 21060, 22981, 25078, 27367, 29864, 32589])
assert len(POS) == 120
DEC = [0] * 256                          # indice -> delta (entradas 120..136 nao usadas)
for i, v in enumerate(POS):
    DEC[i] = v
for i in range(1, len(POS)):
    DEC[256 - i] = -POS[i]
_pares = sorted([(v, i) for i, v in enumerate(POS)] + [(-POS[i], 256 - i) for i in range(1, len(POS))])
_vals = [v for v, _ in _pares]
_idx = [i for _, i in _pares]


def _melhor(dl):
    j = bisect.bisect_left(_vals, dl)
    c = [k for k in (j - 1, j) if 0 <= k < len(_vals)]
    return min(c, key=lambda k: abs(_vals[k] - dl))


# dl em [-65535, 65535] -> indice de byte da entrada mais proxima
LUT = [_idx[_melhor(dl)] for dl in range(-65535, 65536)]

CFG = {
    'intro': dict(arq='INTRO', voz='narrador', sve='INTRO.SVE.json', original_ate=97.0, cruz=1.0,
                  falas=lambda s: not s.startswith('NAR_')),
    'ovrintro': dict(arq='OVRINTRO', voz='overseer', sve='OVRINTRO.SVE.json', original_ate=0.0, cruz=0.0,
                     falas=lambda s: s.startswith('OVRINTRO_')),
}


# ---------- leitura do MVE ----------
def parse(d):
    """Devolve (estrutura, audio, quadros). estrutura = [(csz, ctype, [(olen, otype, over)])];
    audio = frames op8 com mask&1: dict(q, olen, n, chunk); quadros[k] = indice do chunk do k-esimo quadro de video (op 7)."""
    assert d[:20] == b'Interplay MVE File\x1a\x00', 'cabecalho inesperado'
    p = 26; est = []; audio = []; quadros = []; sil_fim = 0
    while p + 4 <= len(d):
        csz, ctype = struct.unpack('<HH', d[p:p + 4]); p += 4; end = p + csz; ops = []
        while p < end:
            olen, ot, ov = struct.unpack('<HBB', d[p:p + 4]); q = p + 4
            assert q + olen <= end, 'opcode passa do fim do bloco'
            ops.append((olen, ot, ov))
            if ot == 7:
                quadros.append(len(est))
            if ot in (8, 9):
                _seq, mask, slen = struct.unpack('<HHH', d[q:q + 6])
                if mask & 1:
                    if ot == 8:
                        n = slen // 4
                        assert olen == 6 + 4 + 2 * n - 2, 'tamanho do op8 nao bate com slen'
                        audio.append(dict(q=q, olen=olen, n=n, chunk=len(est)))
                    else:
                        sil_fim += slen // 4
            p = q + olen
        assert p == end
        est.append((csz, ctype, ops))
    assert p == len(d), 'sobra no fim do arquivo'
    return est, audio, quadros, sil_fim


def decodificar(d, audio):
    """Trilha DPCM -> int16 estereo (N,2), contigua (op9 mask&1 so existe no fim e nao entra)."""
    out = []
    for f in audio:
        b = d[f['q'] + 6:f['q'] + f['olen']]; n = f['n']
        row = list(struct.unpack('<2h', b[:4])); s = [row[:]]; c = 0
        for by in b[4:4 + 2 * n - 2]:
            v = row[c] + DEC[by]
            row[c] = 32767 if v > 32767 else -32768 if v < -32768 else v
            c ^= 1
            if c == 0:
                s.append(row[:])
        assert len(s) == n
        out.append(np.array(s, np.int16))
    return np.concatenate(out)


def recodificar(d, audio, alvo):
    """Grava em d (bytearray) a trilha alvo (N,2 int) nos frames op8. Preditor = 1a amostra-alvo (int16)."""
    cur = 0
    for f in audio:
        n = f['n']; seg = alvo[cur:cur + n].tolist(); cur += n
        row = list(seg[0]); out = bytearray(struct.pack('<2h', *row)); c = 0
        for k in range(2 * n - 2):
            tgt = seg[k // 2 + 1][c]
            i = LUT[tgt - row[c] + 65535]
            v = row[c] + DEC[i]
            row[c] = 32767 if v > 32767 else -32768 if v < -32768 else v
            out.append(i); c ^= 1
        assert len(out) == f['olen'] - 6
        d[f['q'] + 6:f['q'] + f['olen']] = out
    assert cur == len(alvo), 'alvo com tamanho diferente da trilha'


def tempo_quadro(audio, quadros, n):
    """Segundo (na linha do tempo do audio) em que o quadro de video n aparece = n / QPS.
    O MVE guarda 14 blocos de audio antes do 1o quadro (pre-carga de ~0,94 s), mas o audio toca desde o inicio junto com
    o timer do video: confirmado pelo inicio da voz inglesa original, que bate com n/QPS (e nao com a posicao no arquivo)."""
    return n / QPS


# ---------- E/S de wav ----------
def ler_est(p):
    w = wave.open(str(p)); assert w.getframerate() == SR and w.getnchannels() == 2
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2)


def gravar_est(p, x):
    o = wave.open(str(p), 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR)
    o.writeframes(np.clip(np.round(x), -32768, 32767).astype('<i2').tobytes()); o.close()


def mve_orig(nome):
    return REPO / 'extraido' / 'ART' / 'CUTS' / f'{CFG[nome]["arq"]}.MVE'


# ---------- separar (Demucs) ----------
def separar(nome):
    if SP_VS:
        sys.path.append(SP_VS)
    import torch
    import torchaudio.functional as F
    from demucs.apply import apply_model
    from demucs.pretrained import get_model
    TRAB.mkdir(parents=True, exist_ok=True)
    d = mve_orig(nome).read_bytes(); _, audio, _, _ = parse(d)
    x = decodificar(d, audio).astype(np.float32).T / 32768
    gravar_est(TRAB / f'{nome}-original.wav', x.T * 32768)
    dev = torch.device('cuda:0'); print('dispositivo:', torch.cuda.get_device_name(0))
    m = get_model('htdemucs'); m.to(dev).eval()
    t44 = F.resample(torch.from_numpy(x), SR, m.samplerate); ref = t44.mean(0); mu, sd = ref.mean(), ref.std()
    with torch.no_grad():
        out = apply_model(m, ((t44 - mu) / sd)[None].to(dev), device=dev, shifts=1, split=True, overlap=0.25)[0].cpu() * sd + mu
    voc = out[m.sources.index('vocals')]; fundo = out.sum(0) - voc
    for suf, y in (('voz-en', voc), ('fundo', fundo)):
        y = F.resample(y, m.samplerate, SR).clamp(-1, 1).numpy().T
        gravar_est(TRAB / f'{nome}-{suf}.wav', y * 32767)
    print('ok; VRAM pico GB', round(torch.cuda.max_memory_allocated(0) / 2**30, 2))


# ---------- plano de sincronia ----------
def mapear_legendas(sve, falas):
    """Para cada fala (som, texto) acha o quadro da legenda em que ela comeca.
    Devolve [(quadro, fracao, indice_da_legenda)]; fracao>0 quando a fala comeca no meio de uma legenda."""
    ent = [e for e in sve['entradas'] if toks(e['pt'])]
    fluxo = []; dono = []
    for k, e in enumerate(ent):
        for t in toks(e['pt']):
            fluxo.append(t); dono.append(k)
    res = []; pos = 0
    for som, texto in falas:
        tk = toks(texto)
        # procura o primeiro token da fala a partir de pos, exigindo que os 3 primeiros batam
        ach = None
        for i in range(pos, len(fluxo)):
            if fluxo[i:i + min(3, len(tk))] == tk[:min(3, len(tk))]:
                ach = i; break
        assert ach is not None, f'fala {som} sem legenda correspondente'
        k = dono[ach]; ini = dono.index(k)
        nk = sum(1 for x in dono if x == k)
        frac = (ach - ini) / nk
        res.append((ent[k]['n'], frac, k))
        pos = ach + len(tk)
    return res, ent


def _rms20(voz):
    mono = voz.astype(float).mean(1); h = int(SR * 0.02)
    rms = np.sqrt((mono[:len(mono) // h * h].reshape(-1, h) ** 2).mean(1))
    return rms, max(np.percentile(rms[rms > 0], 90) * 0.12, 150)


def onset_ingles(voz, t0, antes=0.5, depois=0.8):
    """Inicio da voz inglesa original (stem do Demucs) em [t0-antes, t0+depois]; None se nao achar."""
    rms, thr = _rms20(voz)
    a = max(int((t0 - antes) / 0.02), 0); b = min(int((t0 + depois) / 0.02), len(rms))
    if b <= a:
        return None
    ativo = rms[a:b] > thr
    if not ativo.any():
        return None
    i = a + int(np.argmax(ativo))
    if i == a:                                    # ja estava falando: volta ate a subida
        while i > max(a - 60, 0) and rms[i - 1] > thr:
            i -= 1
    return i * 0.02


def onset_apos_pausa(voz, t_ini, t_fim, t_est):
    """Fala que comeca no meio de uma legenda: fim da pausa (>=0,15 s) da voz inglesa mais proxima de t_est."""
    rms, thr = _rms20(voz)
    a = int(t_ini / 0.02); b = min(int(t_fim / 0.02), len(rms)); melhor = None; i = a
    while i < b:
        if rms[i] <= thr:
            j = i
            while j < b and rms[j] <= thr:
                j += 1
            if (j - i) >= 8 and j < b:
                if melhor is None or abs(j * 0.02 - t_est) < abs(melhor - t_est):
                    melhor = j * 0.02
            i = j
        else:
            i += 1
    return melhor


def montar(nome):
    cfg = CFG[nome]
    d = bytearray(mve_orig(nome).read_bytes()); est, audio, quadros, sil_fim = parse(bytes(d))
    orig = ler_est(TRAB / f'{nome}-original.wav'); fundo = ler_est(TRAB / f'{nome}-fundo.wav')
    voz_en = ler_est(TRAB / f'{nome}-voz-en.wav')
    N = len(orig); assert len(fundo) == N
    dur = N / SR
    vz = DUBLAGEM / cfg['voz']
    todas = ler_json(vz / 'falas.json')['falas']
    linhas = [(f['som'], f['texto']) for f in todas]
    x, sr = _ler_mono(vz / 'bruto.wav')
    A, first, last, acerto, falt = alinhar(ler_json(vz / 'bruto.asr.json'), linhas)
    cut = _cortes(x, sr, A, first, last)
    usar = [i for i, (s, _) in enumerate(linhas) if cfg['falas'](s)]
    assert usar == list(range(len(usar))), 'as falas do video tem que vir primeiro no bruto.wav'
    sve = ler_json(REPO / 'traducao' / 'trabalho' / 'CUTS' / cfg['sve'])
    mapa, ent = mapear_legendas(sve, [linhas[i] for i in usar])
    # alvo de cada fala: tempo do quadro da legenda (+ fracao ate a proxima legenda) e inicio ingles se bater
    alvo = []
    for (n, frac, k), i in zip(mapa, usar):
        t_leg = tempo_quadro(audio, quadros, n)
        if frac:                                  # comeca no meio da legenda: estima e refina pela pausa inglesa
            prox = ent[k + 1]['n'] if k + 1 < len(ent) else n + 60
            t_prox = tempo_quadro(audio, quadros, prox)
            t_leg = t_leg + frac * (t_prox - t_leg)
            en = onset_apos_pausa(voz_en, tempo_quadro(audio, quadros, n), t_prox, t_leg)
            t = en if (en is not None and abs(en - t_leg) <= 1.0) else t_leg
        else:
            en = onset_ingles(voz_en, t_leg)      # voz inglesa entra de 0 a ~0,6 s depois da legenda
            t = en if en is not None else t_leg
        alvo.append(dict(som=linhas[i][0], quadro=n, frac=round(frac, 2), t_leg=t_leg, t_en=en, t_alvo=t,
                         asr=round(acerto[i], 2)))
    # segmentos prontos (22050 mono) e tempo
    segs = []
    for i in usar:
        seg = _comprimir_pausas(preparar_fala(x[int(cut[i] * sr):int(cut[i + 1] * sr)], sr).astype(float))
        segs.append(seg)
    plano = _agendar(alvo, [len(s) / SR for s in segs], dur)
    # tempo (atempo) e colocacao
    voz = np.zeros(N)
    for p, seg in zip(plano, segs):
        s = seg.astype(float)
        if p['tempo'] > 1.0001:
            s = _atempo(s, p['tempo'])
        a = int(round(p['inicio'] * SR)); b = a + len(s)
        assert 0 <= a and b <= N, f'fala {p["som"]} passa do fim do video'
        assert not voz[a:b].any(), f'fala {p["som"]} sobrepoe outra'
        voz[a:b] = s; p['fim'] = b / SR
    # ganho: igualar o nivel (RMS nas partes ativas) ao da voz inglesa original na mesma regiao
    ref_rms = _rms_ativo(voz_en.astype(float).mean(1), _mascara(plano, N, 0.0))
    meu_rms = _rms_ativo(voz, voz != 0)
    ganho = ref_rms / meu_rms if meu_rms and ref_rms else 0.7
    ganho = float(np.clip(ganho, 0.35, 1.2))
    voz *= ganho
    # fundo: original ate 'original_ate' (musica cantada), crossfade, depois so o fundo do Demucs
    t = np.arange(N) / SR
    if cfg['original_ate']:
        w = np.clip((t - cfg['original_ate']) / cfg['cruz'], 0, 1)[:, None]
        base = orig * (1 - w) + fundo * w
    else:
        base = fundo.astype(float)
    mix = base + voz[:, None]
    pico = np.abs(mix).max()
    lim = 32767 * 0.97
    if pico > lim:
        mix *= lim / pico
    mix = np.round(mix)
    gravar_est(TRAB / f'{nome}-ptbr.wav', mix)
    recodificar(d, audio, mix.astype(int))
    VIDEOS.mkdir(parents=True, exist_ok=True)
    (VIDEOS / f'{cfg["arq"]}.MVE').write_bytes(bytes(d))
    for p in plano:
        p['t_leg'] = round(p['t_leg'], 3); p['t_alvo'] = round(p['t_alvo'], 3)
        p['t_en'] = None if p['t_en'] is None else round(p['t_en'], 3)
        p['inicio'] = round(p['inicio'], 3); p['fim'] = round(p['fim'], 3); p['tempo'] = round(p['tempo'], 3)
    json.dump(dict(video=cfg['arq'], ganho_voz=round(ganho, 3), pico_antes_limite=float(pico), duracao=round(dur, 2),
                   silencio_final_amostras=sil_fim, falas=plano), open(TRAB / f'{nome}-plano.json', 'w', encoding='utf8'),
              ensure_ascii=False, indent=1)
    print('ok', cfg['arq'], 'ganho', round(ganho, 3), 'pico', pico)
    for p in plano:
        print(f'{p["som"]:11s} leg {p["t_leg"]:7.2f} en {p["t_en"] if p["t_en"] is None else round(p["t_en"],2)} '
              f'ini {p["inicio"]:7.2f} fim {p["fim"]:7.2f} tempo {p["tempo"]:.3f} desvio {p["inicio"]-p["t_leg"]:+.2f} {p["nota"]}')


def _ler_mono(p):
    w = wave.open(str(p)); assert w.getnchannels() == 1 and w.getsampwidth() == 2
    return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float), w.getframerate()


def _cortes(x, sr, A, first, last):
    import importlib
    return importlib.import_module('cortar').cortes(x, sr, A, first, last)


def _comprimir_pausas(seg, maior=0.35, para=0.25):
    """Pausas internas (silencio) maiores que 'maior' s passam a durar 'para' s (corta o meio do silencio)."""
    h = int(SR * 0.02); r = np.sqrt((seg[:len(seg) // h * h].reshape(-1, h) ** 2).mean(1))
    thr = max(r.max() * 0.02, 60); sil = r < thr; cortes = []; i = 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]:
                j += 1
            if (j - i) * 0.02 > maior and i > 0 and j < len(sil):
                excesso = int(((j - i) * 0.02 - para) * SR)
                meio = (i + j) // 2 * h
                cortes.append((meio - excesso // 2, meio - excesso // 2 + excesso))
            i = j
        else:
            i += 1
    for a, b in reversed(cortes):
        seg = np.concatenate([seg[:a], seg[b:]])
    return seg


def _atempo(s, f):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                        '-af', f'atempo={f:.5f}', '-f', 's16le', '-'], input=np.clip(s, -32768, 32767).astype('<i2').tobytes(),
                       capture_output=True, check=True).stdout
    return np.frombuffer(p, '<i2').astype(float)


def _mascara(plano, N, _):
    m = np.zeros(N, bool)
    for p in plano:
        m[int(p['inicio'] * SR):int(p['inicio'] * SR + p['dur'] / p['tempo'] * SR)] = True
    return m


def _rms_ativo(x, m):
    v = x[m]
    if not len(v):
        return 0.0
    a = np.abs(v); v = v[a > 0.05 * a.max()]
    return float(np.sqrt((v ** 2).mean())) if len(v) else 0.0


def _agendar(alvo, durs, total, folga=0.15, max_tempo=1.15):
    """Posiciona as falas em ordem, sem sobrepor e sem passar do fim do video.
    1) cada fala so acelera (atempo ate max_tempo) o que precisa para caber ate a proxima legenda;
    2) acha o MENOR desvio maximo D (busca binaria) com que todas cabem, cada inicio em [alvo-D, alvo+D];
       se D passar de 1 s, acelera todas um pouco mais (ate max_tempo) e tenta de novo;
    3) cada fala fica o mais perto possivel do seu alvo, respeitando que as seguintes ainda caibam."""
    n = len(alvo); T = [a['t_alvo'] for a in alvo]; fim_video = total - 0.1
    prop = []
    for i in range(n):
        janela = (T[i + 1] - T[i] - folga) if i + 1 < n else (fim_video - T[i])
        prop.append(min(max(durs[i] / janela, 1.0), max_tempo) if janela > 0 else max_tempo)

    def viavel(D, tp):
        fim = -1e9; d = [durs[i] / tp[i] for i in range(n)]
        for i in range(n):
            s = max(T[i] - D, fim + folga if i else 0.0)
            if s > T[i] + D + 1e-9:
                return False
            fim = s + d[i]
        return fim <= fim_video

    piso = 1.0
    while True:
        tp = [max(t, piso) for t in prop]
        lo, hi = 0.0, 30.0
        if not viavel(hi, tp):
            raise SystemExit('nao cabe nem com desvio de 30 s')
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if viavel(mid, tp) else (mid, hi)
        if hi <= 1.0 or piso >= max_tempo - 1e-9:
            break
        piso = min(piso + 0.01, max_tempo)
    D = hi + 1e-6; d = [durs[i] / tp[i] for i in range(n)]
    L = [0.0] * n; prox = fim_video
    for i in range(n - 1, -1, -1):                      # inicio mais tarde possivel de cada fala
        L[i] = min(T[i] + D, prox - d[i]); prox = L[i] - folga
    plano = []; fim_ant = None
    for i, a in enumerate(alvo):
        ini = min(max(T[i], 0.0 if fim_ant is None else fim_ant + folga), L[i])
        nota = []
        if tp[i] > 1.0001:
            nota.append(f'atempo {tp[i]:.2f}')
        if ini < T[i] - 0.05:
            nota.append(f'inicio avancado {T[i] - ini:.2f}s')
        if ini > T[i] + 0.05:
            nota.append(f'inicio atrasado {ini - T[i]:.2f}s')
        if ini + d[i] > total - 0.05:
            nota.append('PASSA DO FIM')
        plano.append(dict(som=a['som'], quadro=a['quadro'], t_leg=a['t_leg'], t_en=a['t_en'], t_alvo=T[i], asr=a['asr'],
                          inicio=ini, dur=durs[i], tempo=tp[i], nota='; '.join(nota) or 'ok'))
        fim_ant = ini + d[i]
    return plano


# ---------- estrutura ----------
def estrutura(nome):
    cfg = CFG[nome]
    a = mve_orig(nome).read_bytes(); b = (VIDEOS / f'{cfg["arq"]}.MVE').read_bytes()
    assert len(a) == len(b), f'tamanhos diferentes {len(a)} {len(b)}'
    ea, au, qa, _ = parse(a); eb, bu, qb, _ = parse(b)
    assert ea == eb and au == bu and qa == qb, 'estrutura (blocos/opcodes) diferente'
    ma = bytearray(a); mb = bytearray(b)
    for f in au:                                   # zera so os bytes de audio e compara o resto
        ma[f['q'] + 6:f['q'] + f['olen']] = b'\0' * (f['olen'] - 6)
        mb[f['q'] + 6:f['q'] + f['olen']] = b'\0' * (f['olen'] - 6)
    assert ma == mb, 'ha bytes alterados fora da trilha de audio'
    dif = sum(1 for f in au if a[f['q'] + 6:f['q'] + f['olen']] != b[f['q'] + 6:f['q'] + f['olen']])
    print(f'{cfg["arq"]}: OK tamanho {len(a)}, {sum(len(o) for _, _, o in ea)} opcodes iguais, '
          f'{len(au)} quadros de audio ({dif} com bytes diferentes), todo o resto byte-identico')


# ---------- checagens (decodifica o MVE final e compara) ----------
def _ebur128(wav, ini=None, dur=None):
    cmd = ['ffmpeg', '-hide_banner', '-nostats']
    if ini is not None:
        cmd += ['-ss', f'{ini:.2f}', '-t', f'{dur:.2f}']
    p = subprocess.run(cmd + ['-i', str(wav), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
    t = p.stderr.split('Summary:')[-1]
    import re
    g = lambda r: float(re.search(r + r'\s+(-?[\d.]+)', t).group(1))
    return dict(I=g(r'I:'), LRA=g(r'LRA:'), pico_real=g(r'Peak:'))


def checar(nome):
    cfg = CFG[nome]; arq = cfg['arq']
    estrutura(nome)
    plano = json.load(open(TRAB / f'{nome}-plano.json', encoding='utf8'))
    mve = VIDEOS / f'{arq}.MVE'; dec = TRAB / f'{nome}-decodificado.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(mve), '-vn', '-c:a', 'pcm_s16le', str(dec)], check=True)
    # (0) o decodificador do ffmpeg == meu decodificador; trilha final ~ mixagem alvo
    d = mve.read_bytes(); _, au, _, _ = parse(d)
    mine = decodificar(d, au); ff = ler_est(dec); k = min(len(mine), len(ff))
    igual = float((mine[:k] == ff[:k]).mean())
    alvo = ler_est(TRAB / f'{nome}-ptbr.wav').astype(float); m = min(len(alvo), len(ff))
    snr = 10 * np.log10((alvo[:m] ** 2).sum() / ((alvo[:m] - ff[:m]) ** 2).sum())
    clip = int((np.abs(ff.astype(int)) >= 32767).sum())
    # (a) ASR do audio final
    asr_p = TRAB / f'{nome}-decodificado.asr.json'
    vs = Path(os.environ.get('PY_ASR', sys.executable))  # Python com faster-whisper
    subprocess.run([str(vs), str(Path(__file__).resolve().parent / 'asr.py'), str(dec), str(asr_p), '6'], check=True,
                   env=dict(os.environ, HF_HUB_OFFLINE='1', PYTHONIOENCODING='utf-8'), capture_output=True)
    todas = ler_json(DUBLAGEM / cfg['voz'] / 'falas.json')['falas']
    usar = [(f['som'], f['texto']) for f in todas if cfg['falas'](f['som'])]
    NUM = {'2077': 'dois mil e setenta e sete', '21': 'vinte e um', '13': 'treze'}      # o whisper escreve numeros em digitos
    asr = [[NUM.get(w[0].strip().strip('.,;:!?'), w[0]), w[1], w[2]] for w in ler_json(asr_p)]
    A, first, last, acerto, falt = alinhar(asr, usar)
    # (b) inicio medido pelo ASR do audio final x quadro da legenda
    linhas = []
    for p, i in zip(plano['falas'], range(len(usar))):
        ini_asr = A[first[i]][1] if first[i] is not None else None
        linhas.append(dict(p, acerto=round(acerto[i], 2), asr_ini=ini_asr, falta=falt[i]))
    # (c) loudness
    sp_ini = min(p['inicio'] for p in plano['falas']); sp_fim = max(p['fim'] for p in plano['falas'])
    orig_wav = TRAB / f'{nome}-original.wav'
    loud = dict(original=_ebur128(orig_wav), final=_ebur128(dec),
                original_fala=_ebur128(orig_wav, sp_ini, sp_fim - sp_ini), final_fala=_ebur128(dec, sp_ini, sp_fim - sp_ini))
    res = dict(video=arq, estrutura='OK', decodificador_igual_ffmpeg=igual, snr_dpcm_db=round(float(snr), 1), amostras_clip=clip,
               media_acerto=round(float(np.mean(acerto)), 3), min_acerto=round(float(min(acerto)), 3), loudness=loud, falas=linhas,
               duracao_orig_s=round(len(mine) / SR, 2), duracao_final_s=round(len(ff) / SR, 2))
    json.dump(res, open(TRAB / f'{nome}-checagem.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    dev = [abs(l['asr_ini'] - l['t_leg']) for l in linhas if l['asr_ini'] is not None]
    devp = [abs(l['inicio'] - l['t_leg']) for l in linhas]
    print(f'{arq}: decodificador==ffmpeg {igual:.4f}; SNR DPCM {snr:.1f} dB; clip {clip}; ASR media {np.mean(acerto):.3f} '
          f'min {min(acerto):.2f}; desvio max (ASR) {max(dev):.2f}s, (colocado) {max(devp):.2f}s')
    print('loudness', json.dumps(loud))


def relatorio(_=None):
    L = ['# Videos dublados: relatorio', '',
         'Gerado por `pipeline/remixar_mve.py` (separar, montar, checar). Nada foi instalado no jogo.',
         'Tempo da legenda = quadro / %.4f qps. Desvio = inicio colocado - legenda; "ASR" = inicio medido no audio final.' % QPS, '']
    for nome in ('intro', 'ovrintro'):
        r = json.load(open(TRAB / f'{nome}-checagem.json', encoding='utf8'))
        lo = r['loudness']
        L += [f'## {r["video"]}.MVE', '',
              f'- Estrutura: {r["estrutura"]} (mesmo tamanho, mesmos blocos/opcodes, so bytes de audio mudam).',
              f'- Decodificador proprio == ffmpeg: {r["decodificador_igual_ffmpeg"]*100:.2f}%; SNR da recodificacao DPCM: {r["snr_dpcm_db"]} dB.',
              f'- Duracao do audio: original {r["duracao_orig_s"]} s, final {r["duracao_final_s"]} s. Amostras em clipping: {r["amostras_clip"]}.',
              f'- ASR (faster-whisper medium, pt) do audio final contra o texto: media {r["media_acerto"]}, minimo {r["min_acerto"]}.',
              f'- Loudness (LUFS integrado / LRA / pico real dBTP): original {lo["original"]["I"]} / {lo["original"]["LRA"]} / {lo["original"]["pico_real"]}; '
              f'final {lo["final"]["I"]} / {lo["final"]["LRA"]} / {lo["final"]["pico_real"]}.',
              f'- Mesmo, so no trecho das falas: original {lo["original_fala"]["I"]}, final {lo["final_fala"]["I"]} LUFS.', '',
              '| fala | quadro | legenda s | voz EN s | inicio s | fim s | tempo | desvio colocado | ASR ini s | desvio ASR | acerto | nota |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|']
        for l in r['falas']:
            ai = l['asr_ini']
            L.append(f'| {l["som"]} | {l["quadro"]} | {l["t_leg"]:.2f} | {"-" if l["t_en"] is None else format(l["t_en"], ".2f")} | '
                     f'{l["inicio"]:.2f} | {l["fim"]:.2f} | {l["tempo"]:.2f} | {l["inicio"] - l["t_leg"]:+.2f} | '
                     f'{"-" if ai is None else format(ai, ".2f")} | {"-" if ai is None else format(ai - l["t_leg"], "+.2f")} | '
                     f'{l["acerto"]:.2f} | {l["nota"]} |')
        L.append('')
    L += ['## Notas', '',
          '- Linha do tempo: o audio toca desde o inicio junto com o timer do video; legenda do quadro n = n/qps s (o inicio da voz inglesa original, separada pelo Demucs, confirma; o MVE guarda 14 blocos de audio de pre-carga antes do 1o quadro, que nao contam).',
          '- INTRO: ate 97 s fica o audio original (musica "Maybe" cantada), crossfade de 1 s e depois so o fundo do Demucs (sem a voz inglesa) + narracao nova. A fala PT sai ~15% mais longa que a inglesa: todas com atempo 1,15 (o maximo), pausas internas > 0,5 s encurtadas para 0,4 s, e o agendador procura o menor desvio maximo (busca binaria) sem sobrepor falas (folga minima 0,15 s) e sem passar do fim. B2/B3 saem ate ~1,8 s antes da legenda e C2 ~1,9 s depois; as falas A e B4/C4 ficam a menos de 0,5 s.',
          '- OVRINTRO: so o fundo do Demucs + voz nova; OVRINTRO_6 comeca no meio da legenda do quadro 470 (a legenda junta duas falas); o inicio vem da pausa da voz inglesa (estimado, +0,85 s do inicio da legenda).',
          '- Nivel da voz nova igualado ao da voz inglesa original (RMS nas partes ativas); limitador a 97% de fundo de escala.',
          '- O inicio medido pelo ASR (palavra com tempo do whisper) tem erro de ~0,2 a 1 s por palavra; vale como conferencia de ordem de grandeza (ex.: OVRINTRO_9 mede +0,95 s do colocado por causa da reticencia inicial). O inicio colocado e exato (a amostra).',
          '- ASR por fala abaixo de 0,85: B1 0,90 (ok), C4 0,88 (ok), OVRINTRO_3 0,79 (o whisper nao reconheceu "pifou de vez" nem "provisorio"; media 0,966).', '']
    (VIDEOS / 'relatorio.md').write_text('\n'.join(L), encoding='utf8')


if __name__ == '__main__':
    cmd, nome = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None
    {'separar': separar, 'montar': montar, 'estrutura': estrutura, 'checar': checar, 'relatorio': relatorio}[cmd](nome)
