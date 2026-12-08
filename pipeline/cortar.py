"""Corta o áudio de um pedido em falas (por ASR), codifica cada fala em .ACM, confere e instala.

Uso (Python com numpy):
  python pipeline/cortar.py --wav dublagem/aradesh/voz/bloco-unico.wav --asr dublagem/aradesh/voz/bloco-unico.asr.json \
      --falas dublagem/aradesh/falas.json --pasta ARDSH --acm dublagem/aradesh/acm --chave aradesh
Opções:
  --sons A,B,C   só essas falas, nesta ordem (o áudio tem que conter exatamente elas)
  --sem-instalar não copia para o jogo
  --sem-gravar-cortes  não mexe em dublagem/cortes-asr.json
"""
import argparse
import shutil
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import (DUBLAGEM, FALA_JOGO, REPO, alinhar, codificar_e_conferir, gravar_json, ler_json, ler_wav,
                   preparar_fala, suspeita)


def cortes(x, sr, A, first, last):
    L = len(first)
    fr = int(sr * 0.01)
    rms = np.sqrt(np.convolve((x[:len(x) // fr * fr].reshape(-1, fr) ** 2).mean(1), np.ones(3) / 3, 'same'))
    cut = [0.0]
    for i in range(L - 1):
        e = A[last[i]][2] if last[i] is not None else cut[-1] + 0.3
        j = i + 1
        while j < L and first[j] is None:
            j += 1
        s = A[first[j]][1] if j < L else len(x) / sr
        if s < e:
            e, s = (e + s) / 2, (e + s) / 2
        a, b = e, s
        if b - a < 0.15:
            a -= 0.15; b += 0.15
        ia, ib = max(int(a * 100), 0), min(int(b * 100) + 1, len(rms))
        k = ia + int(np.argmin(rms[ia:ib])) if ib > ia else ia
        cut.append(max(k / 100, cut[-1] + 0.2))
    cut.append(len(x) / sr)
    return cut


def main():
    ap = argparse.ArgumentParser()
    for k in ('wav', 'asr', 'falas', 'pasta', 'acm', 'chave'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--sons'); ap.add_argument('--sem-instalar', action='store_true')
    ap.add_argument('--sem-gravar-cortes', action='store_true')
    a = ap.parse_args()

    falas = {f['som']: f['texto'] for f in ler_json(a.falas)['falas']}
    sons = [s.strip() for s in a.sons.split(',')] if a.sons else list(falas)
    linhas = [(s, falas[s]) for s in sons]
    x, sr = ler_wav(a.wav)
    A, first, last, acerto, falt = alinhar(ler_json(a.asr), linhas)
    cut = cortes(x, sr, A, first, last)
    orig = {o.upper() for o in ler_json(REPO / 'extraido' / 'acm-por-pasta.json').get(a.pasta, [])}
    dest_repo = Path(a.acm); dest_repo.mkdir(parents=True, exist_ok=True)
    dest_jogo = FALA_JOGO / a.pasta
    if not a.sem_instalar:
        dest_jogo.mkdir(parents=True, exist_ok=True)

    res = []; alertas = []; snrs = []
    for i, (som, t) in enumerate(linhas):
        pc = preparar_fala(x[int(cut[i] * sr):int(cut[i + 1] * sr)], sr)
        fn = som.upper()[:8] + '.ACM'  # o jogo guarda os sons em nome 8.3 (Over_61aS -> OVER_61A.ACM)
        ok, snr, dur = codificar_e_conferir(pc, dest_repo / fn); snrs.append(snr)
        if len(som) > 8:  # cópia com o nome inteiro, caso o motor procure assim
            shutil.copy(dest_repo / fn, dest_repo / (som.upper() + '.ACM'))
        if not a.sem_instalar:
            shutil.copy(dest_repo / fn, dest_jogo / fn)
        res.append({'som': som, 'ini': round(cut[i], 2), 'fim': round(cut[i + 1], 2), 'asr': round(acerto[i], 2), 'ok': ok})
        motivos = []
        if acerto[i] < 0.6: motivos.append(f'ASR {acerto[i]:.2f}')
        if not ok: motivos.append('ACM não confere')
        if som.upper()[:8] not in orig: motivos.append('nome não existe no jogo')
        if suspeita(falt[i]): motivos.append('faltando: ' + ' '.join(falt[i]))
        if motivos:
            ouvido = ' '.join(w[0] for w in A if cut[i] <= w[1] < cut[i + 1])
            alertas.append(f'  ALERTA {som}: {"; ".join(motivos)}\n     texto: {t[:90]}\n     ouvido: {ouvido[:90]}')

    print(f'{a.chave}: {len(res)} falas, ASR médio {np.mean(acerto):.2f}, ACM ok {sum(e["ok"] for e in res)}/{len(res)}, '
          f'SNR médio {np.mean(snrs):.1f} dB, {"instalado em " + str(dest_jogo) if not a.sem_instalar else "não instalado"}')
    print('\n'.join(alertas) if alertas else '  sem alertas')
    if not a.sem_gravar_cortes:
        cf = DUBLAGEM / 'cortes-asr.json'
        tudo = ler_json(cf) if cf.exists() else {}
        tudo[a.chave] = res; gravar_json(tudo, cf)


if __name__ == '__main__':
    main()
