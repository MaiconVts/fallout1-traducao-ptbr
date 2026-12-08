"""Monta a pasta pacote/DATA (texto, dublagem, vídeos e interface) e gera o ZIP de distribuição.

Uso: python pipeline/empacotar.py [--saida <pasta do zip>]     (padrão: ~/Downloads)
A pasta pacote/ do repositório é o pacote: DATA/ mais os instaladores. O ZIP leva essa pasta com o nome
Fallout1-PTBR/. Antes de compactar, confere se nada falta: cada voz com .ACM e .LIP (o Narrador só .ACM),
os 2 vídeos, as 36 telas e os 695 textos mais os 2 extras.
"""
import shutil
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'pipeline'))
from cortar_todos import PASTA  # voz -> pasta do jogo em SOUND/SPEECH


def copiar(origem, destino, padrao='*'):
    n = 0
    for f in sorted(origem.rglob(padrao)):
        if f.is_file():
            alvo = destino / f.relative_to(origem)
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, alvo)
            n += 1
    return n


def main():
    saida = Path(sys.argv[sys.argv.index('--saida') + 1]) if '--saida' in sys.argv else Path.home() / 'Downloads'
    pac = RAIZ / 'pacote'
    data = pac / 'DATA'
    if data.exists():
        shutil.rmtree(data)
    erros, cont = [], {}
    cont['texto'] = copiar(RAIZ / 'traducao' / 'saida', data / 'TEXT' / 'PORTUGUESE')
    cont['extras'] = copiar(RAIZ / 'traducao' / 'extra', data / 'TEXT' / 'PORTUGUESE')
    cont['acm'] = cont['lip'] = 0
    for voz, pasta in sorted(PASTA.items()):
        d = RAIZ / 'dublagem' / voz
        a = copiar(d / 'acm', data / 'SOUND' / 'SPEECH' / pasta, '*.ACM')
        l = copiar(d / 'lip', data / 'SOUND' / 'SPEECH' / pasta, '*.LIP') if voz != 'narrador' else 0
        if not a or (voz != 'narrador' and not l):
            erros.append(f'{voz}: {a} ACM, {l} LIP')
        cont['acm'] += a
        cont['lip'] += l
    for v in ('INTRO.MVE', 'OVRINTRO.MVE'):
        f = RAIZ / 'dublagem' / 'videos' / v
        if f.exists():
            (data / 'ART' / 'CUTS').mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, data / 'ART' / 'CUTS' / v)
        else:
            erros.append(f'falta {v}')
    cont['telas'] = copiar(RAIZ / 'traducao' / 'arte-saida', data)
    esperado = {'texto': 695, 'extras': 2, 'telas': 36}
    erros += [f'{k}: {cont[k]} (esperado {v})' for k, v in esperado.items() if cont[k] != v]
    print('Conteúdo:', ', '.join(f'{k} {v}' for k, v in cont.items()), '+ 2 vídeos')
    if erros:
        sys.exit('ERRO, pacote incompleto:\n  ' + '\n  '.join(erros))
    zp = saida / 'fallout1-ptbr.zip'
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(pac.rglob('*')):
            if f.is_file():
                info = zipfile.ZipInfo.from_file(f, 'Fallout1-PTBR/' + f.relative_to(pac).as_posix())
                if f.suffix == '.sh':
                    info.external_attr = (0o100755 << 16)
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, f.read_bytes(), compresslevel=9)
    print(f'ZIP: {zp} ({zp.stat().st_size / 2**20:.1f} MiB)')


if __name__ == '__main__':
    main()
