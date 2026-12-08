"""Pós-processamento de cada voz: bruto.wav -> processado.wav (mesma duração e tempos, para o corte por ASR valer).

Uso: python pipeline/pos_vozes.py [<voz> ...]   (sem argumento: todas as vozes com bruto.wav)
- altura com rubberband (não muda a velocidade), equalização e rouquidão conforme biblia/vozes.md;
- The Master: três camadas da mesma fala (original, -7 e -12 semitons metálica), alternando qual domina;
- volume final igualado ao das falas originais do jogo (~-14 LUFS, medido em 07/12/2026), pico de amostra <= -3 dBFS.
Grava dublagem/<voz>/processado.wav e dublagem/pos-vozes.json (filtro e loudness de cada voz).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DUB = RAIZ / 'dublagem'
ALVO_LUFS = -14.0


def st(n):
    return f'rubberband=pitch={2 ** (n / 12):.5f}:formant=shifted'


ROUCO = 'volume=8dB,asoftclip=type=atan,volume=-8dB'
FILTROS = {
    'gizmo': st(-1) + ',bass=g=2:f=150',
    'harold': st(-1) + ',' + ROUCO + ',lowpass=f=4200',
    'set': 'volume=11dB,asoftclip=type=tanh,volume=-11dB,equalizer=f=7000:t=h:w=4000:g=4,highpass=f=110',
    'harry': st(-4) + ',bass=g=5:f=120',
    'rhombus': st(-1),
    'maxson': st(-1) + ',bass=g=2:f=140,tremolo=f=5:d=0.04',
    'lieutenant': st(-2) + ',bass=g=4:f=120',
}
# The Master: A original, B -7 st, C -12 st metálica; volumes alternando (períodos diferentes), atrasos de 5-15 ms, reverb curta
MASTER = ('[0:a]asplit=3[a][b][c];'
          "[a]volume='0.35+0.45*(0.5+0.5*sin(2*PI*t/5.3))':eval=frame[a2];"
          f"[b]{st(-7)},adelay=7,volume='0.35+0.45*(0.5+0.5*sin(2*PI*t/5.3+2.1))':eval=frame[b2];"
          f"[c]{st(-12)},flanger=delay=2:depth=2:speed=0.6:regen=-60,adelay=13,"
          "volume='0.25+0.35*(0.5+0.5*sin(2*PI*t/5.3+4.2))':eval=frame[c2];"
          '[a2][b2][c2]amix=inputs=3:normalize=0,aecho=0.8:0.6:35|60:0.22|0.12[s]')


def medir(wav):
    r = subprocess.run(['ffmpeg', '-nostats', '-i', str(wav), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True, encoding='utf8', errors='replace').stderr
    i = re.findall(r'^\s+I:\s+(-?[\d.]+) LUFS', r, re.M)
    p = re.findall(r'^\s+Peak:\s+(-?[\d.inf]+) dBFS', r, re.M)
    return float(i[-1]), (float(p[-1]) if p and p[-1] != '-inf' else -99.0)


def processar(voz):
    src = DUB / voz / 'bruto.wav'; tmp = DUB / voz / 'processado.tmp.wav'; out = DUB / voz / 'processado.wav'
    if voz == 'master':
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-filter_complex', MASTER, '-map', '[s]']
        filtro = MASTER
    else:
        filtro = FILTROS.get(voz, 'anull')
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-af', filtro]
    subprocess.run(cmd + ['-ar', '24000', '-ac', '1', '-c:a', 'pcm_s16le', str(tmp)], check=True)
    lufs, _ = medir(tmp)
    ganho = ALVO_LUFS - lufs
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(tmp), '-af',
                    f'volume={ganho:.2f}dB,alimiter=limit=0.70:attack=2:release=60:level=disabled',
                    '-ar', '24000', '-ac', '1', '-c:a', 'pcm_s16le', str(out)], check=True)
    tmp.unlink()
    lf, pk = medir(out)
    d_in = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(src)],
                                capture_output=True, text=True).stdout)
    d_out = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(out)],
                                 capture_output=True, text=True).stdout)
    res = {'filtro': filtro, 'lufs_antes': lufs, 'lufs': lf, 'pico_dbfs': pk, 'duracao_bruto': d_in, 'duracao': d_out}
    print(f'{voz:11} {lufs:6.1f} -> {lf:6.1f} LUFS, pico {pk:5.1f} dBFS, duração {d_in:.2f} -> {d_out:.2f} s', flush=True)
    return res


def main():
    vozes = sys.argv[1:] or sorted(p.parent.name for p in DUB.glob('*/bruto.wav'))
    reg = DUB / 'pos-vozes.json'
    tudo = json.load(open(reg, encoding='utf8')) if reg.exists() else {}
    for v in vozes:
        tudo[v] = processar(v)
        json.dump(tudo, open(reg, 'w', encoding='utf8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
