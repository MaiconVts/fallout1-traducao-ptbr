"""Sincronia labial: lê/escreve .LIP do Fallout 1 e gera .LIP novo para cada .ACM em PT.
Rodar com um Python que tenha numpy e PIL:
  gerar_lip.py --extrair                 -> extrai .LIP e .ACM originais do MASTER.DAT para extraido/lip/orig/
  gerar_lip.py --validar-orig            -> parseia todos os .LIP originais, ida e volta byte a byte, coerência com o .ACM
  gerar_lip.py --acm-dir D --pasta P --saida S [--falas F] [--sons A,B] [--conferir N]
                                         -> gera S/<SOM>.LIP para cada D/<SOM>.ACM (ou .wav)
Formato e método: docs/pipeline-tecnico.md, seção "Sincronia labial (.LIP)".
"""
import argparse
import re
import struct
import sys
import unicodedata
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum  # noqa: E402

REPO = comum.REPO
ORIG = REPO / 'extraido' / 'lip' / 'orig'
CONFERIR = REPO / 'extraido' / 'lip' / 'conferir'
SR = 22050
BPS = SR * 2            # bytes decodificados por segundo (mono 16 bits); unidade das posições do .LIP
HOP = 0.010             # passo do envelope (s)
CAB = 0x2C


# ---------------------------------------------------------------- formato .LIP (v2, big-endian)
def ler_lip(b):
    """bytes -> dict. Guarda os campos desconhecidos para a ida e volta ser idêntica."""
    if len(b) < CAB:
        raise ValueError('LIP curto demais')
    ver, unk04, flags, unk0c, comp, nf, unk18, nm = struct.unpack('>8I', b[:32])
    if len(b) != CAB + nf + 8 * nm:
        raise ValueError(f'tamanho {len(b)} != {CAB + nf + 8 * nm}')
    marc = [struct.unpack('>II', b[CAB + nf + 8 * i:CAB + nf + 8 * i + 8]) for i in range(nm)]
    return dict(versao=ver, unk04=unk04, flags=flags, unk0c=unk0c, comprimento=comp, unk18=unk18,
                nome=b[32:40], ext=b[40:44], fonemas=bytes(b[CAB:CAB + nf]), marcadores=marc)


def escrever_lip(d):
    out = struct.pack('>8I', d['versao'], d['unk04'], d['flags'], d['unk0c'], d['comprimento'],
                      len(d['fonemas']), d['unk18'], len(d['marcadores']))
    out += d['nome'] + d['ext'] + d['fonemas']
    for t, p in d['marcadores']:
        out += struct.pack('>II', t, p)
    return out


def nome_bytes(som):
    return som.upper().encode('ascii')[:8].ljust(8, b'\0')   # 8 caracteres cabem sem o nulo (ex.: GIZMO_35)


# ---------------------------------------------------------------- .ACM
def cabecalho_acm(b):
    """-> (amostras, canais, taxa). Bytes decodificados = amostras * 2."""
    mag, n, ch, sr = struct.unpack('<IIHH', b[:12])
    if mag != 0x01032897:
        raise ValueError('não é ACM')
    return n, ch, sr


def ler_audio(caminho):
    """-> sinal mono float a 22050 Hz e comprimento decodificado em bytes (o que o jogo mede)."""
    caminho = Path(caminho)
    if caminho.suffix.lower() == '.acm':
        n, ch, sr = cabecalho_acm(caminho.read_bytes()[:12])
        x = comum.decodificar(caminho).astype(float)       # amostras cruas, lidas como mono (como o jogo)
        return x, 2 * n if n else 2 * len(x)
    import subprocess
    d = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', str(caminho), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(d, '<i2').astype(float)
    return x, 2 * len(x)


# ---------------------------------------------------------------- texto -> sílabas
# Quadros da boca (FRM de cabeça, 9 quadros) e um código de fonema representativo de cada
# (codigos de cada quadro em docs/pipeline-tecnico.md; escolhidos entre os mais frequentes nos originais)
CODIGO = {0: 0x00, 1: 0x03, 2: 0x13, 3: 0x01, 4: 0x17, 5: 0x23, 6: 0x11, 7: 0x0A, 8: 0x09}
QUADRO_DE_CODIGO = {c: q for q, cs in {
    0: (0x00,), 1: (2, 3, 5, 6, 7, 0x0C, 0x0E), 2: (0x13, 0x14, 0x15, 0x16, 0x1B, 0x1C, 0x1D, 0x1E, 0x1F, 0x21, 0x22,
                                                      0x25, 0x26, 0x27, 0x28),
    3: (1, 4, 0x0B), 4: (0x17, 0x18), 5: (0x19, 0x1A, 0x23), 6: (0x11, 0x12, 0x20), 7: (8, 0x0A, 0x0F, 0x10),
    8: (9, 0x0D, 0x24, 0x29)}.items() for c in cs}
VOGAL = {'a': 7, 'e': 1, 'o': 8, 'i': 3, 'u': 6}
CONSOANTE = {'b': 4, 'p': 4, 'm': 4, 'f': 3, 'v': 3, 't': 1, 'd': 1, 'n': 1, 'l': 1, 's': 5, 'z': 5, 'x': 5, 'j': 5,
             'r': 2, 'g': 2, 'k': 2, 'q': 2, 'c': 2, 'w': 6}
_VOG = 'aeiouáàâãéêíóôõúü'
_RE_GRUPO = re.compile(f'[{_VOG}]+')


def silabas(texto):
    """Texto PT -> lista de (quadro da consoante inicial ou None, quadro da vogal). Aproximação: um grupo
    de vogais = uma sílaba; vogal forte (a, e, o) manda; consoante inicial = a última antes do grupo."""
    texto = unicodedata.normalize('NFC', texto.lower())
    texto = re.sub(r'\[[^\]]*\]|\{[^}]*\}', ' ', texto)
    saida = []
    for pal in re.findall(r'[a-zçáàâãéêíóôõúü]+', texto):
        pal = pal.replace('ç', 'c')
        for m in _RE_GRUPO.finditer(pal):
            g = unicodedata.normalize('NFD', m.group()).encode('ascii', 'ignore').decode()
            v = next((c for c in g if c in 'aeo'), None) or next((c for c in g if c in 'iu'), 'a')
            ant = pal[m.start() - 1] if m.start() > 0 else None
            if ant == 'h' and m.start() > 1:
                ant = pal[m.start() - 2]
            saida.append((CONSOANTE.get(ant) if ant else None, VOGAL[v]))
    return saida


# ---------------------------------------------------------------- áudio -> envelope e núcleos
def envelope(x, hop=HOP):
    """RMS em dB por quadro de 10 ms (janela de 20 ms)."""
    h = int(SR * hop)
    n = max(len(x) // h - 1, 1)
    q = np.stack([x[i * h:i * h + 2 * h] for i in range(n) if len(x[i * h:i * h + 2 * h]) == 2 * h]) if len(x) >= 2 * h \
        else np.zeros((1, 2 * h))
    return 20 * np.log10(np.sqrt((q ** 2).mean(axis=1)) + 1.0)


def suavizar(e, largura):
    k = np.hanning(largura)
    k /= k.sum()
    p = np.pad(e, (largura // 2, largura // 2), mode='edge')
    return np.convolve(p, k, mode='valid')[:len(e)]


def segmentar(e, hop=HOP):
    """-> (limiar, fala[bool], núcleos[(início, pico, fim) em quadros]). Núcleo = pico do envelope suavizado
    (~sílaba), separado do vizinho por ao menos 80 ms e por um vale de 2,5 dB ou mais."""
    chao, teto = np.percentile(e, 10), np.percentile(e, 95)
    lim = max(chao + 8, teto - 32)
    fala = e > lim
    s = suavizar(e, 7)
    cand = [i for i in range(1, len(s) - 1) if s[i] >= s[i - 1] and s[i] > s[i + 1] and s[i] > lim + 3]
    picos = []
    for i in cand:
        if picos and i - picos[-1] < int(0.08 / hop):
            if s[i] > s[picos[-1]]:
                picos[-1] = i
            continue
        if picos:
            vale = s[picos[-1]:i + 1].min()
            if min(s[picos[-1]], s[i]) - vale < 2.5:      # sem vale real: mesma sílaba, fica o maior
                if s[i] > s[picos[-1]]:
                    picos[-1] = i
                continue
        picos.append(i)
    nuc = []
    for k, p in enumerate(picos):
        ini = 0 if k == 0 else picos[k - 1] + int(np.argmin(s[picos[k - 1]:p + 1]))
        fim = len(s) - 1 if k == len(picos) - 1 else p + int(np.argmin(s[p:picos[k + 1] + 1]))
        nuc.append([ini, p, fim])
    # recorta cada núcleo pela fala (silêncio não é boca aberta)
    for n_ in nuc:
        while n_[0] < n_[1] and not fala[n_[0]]:
            n_[0] += 1
        while n_[2] > n_[1] and not fala[n_[2]]:
            n_[2] -= 1
    return lim, fala, [tuple(n_) for n_ in nuc]


def gerar_fonemas(e, texto, hop=HOP, pausa_min=0.12):
    """-> (lista de (t_seg, quadro), nuc, lim). Cada sílaba vira consoante inicial + vogal; pausa >= 120 ms
    fecha a boca (quadro 0)."""
    lim, fala, nuc = segmentar(e, hop)
    sil = silabas(texto) if texto else []
    ev = [(0.0, 0)]
    N, M = len(nuc), len(sil)
    for k, (ini, pico, fim) in enumerate(nuc):
        t0, tp = ini * hop, pico * hop
        if M:
            cons, vog = sil[round(k * (M - 1) / (N - 1)) if N > 1 else 0]
        else:                                             # sem texto: abertura pela energia
            cons, vog = None, (7 if e[pico] > lim + 14 else 1)
        if k:
            ant_fim = nuc[k - 1][2] * hop
            lacuna = t0 - ant_fim
            if lacuna >= pausa_min:
                ev.append((ant_fim + 0.03, 0))
        if cons is not None and tp - t0 > 0.06:
            ev.append((t0, cons))
            ev.append((t0 + 0.5 * (tp - t0), vog))
        else:
            ev.append((max(t0, tp - 0.04), vog))
        # sílaba longa: segura a vogal e fecha para meia boca no fim
        if (fim - pico) * hop > 0.06:
            ev.append((tp + 0.5 * (fim - pico) * hop, 2))
    if nuc:
        ev.append((min(nuc[-1][2] * hop + 0.03, len(e) * hop), 0))
    return ev, nuc, lim


def montar_lip(ev, som, comp_bytes):
    """Eventos (t, quadro) -> dict de .LIP. Posição em bytes decodificados; fonema i começa no marcador i; o
    último marcador marca o fim do som (marcadores = fonemas + 1)."""
    seq = []
    ult_pos = -1
    for t, q in sorted(ev, key=lambda a: a[0]):
        pos = min(int(round(t * BPS)), comp_bytes)
        if seq and (pos - ult_pos < int(0.025 * BPS)):     # espaçamento mínimo de 25 ms
            if q != 0:
                seq[-1] = (seq[-1][0], q)                    # o mais novo vence, a posição fica
            continue
        if seq and seq[-1][1] == q:
            continue
        seq.append((pos, q))
        ult_pos = pos
    if not seq or seq[0][0] != 0:
        seq.insert(0, (0, 0))
    fon = bytes(CODIGO[q] for _, q in seq)
    marc = [(1, p) for p, _ in seq] + [(1, comp_bytes)]
    return dict(versao=2, unk04=0x5800, flags=0, unk0c=0, comprimento=comp_bytes + 1,  # +1 como nos originais (1595 de 1601)
                unk18=0, nome=nome_bytes(som), ext=b'VOC\0', fonemas=fon, marcadores=marc)


# ---------------------------------------------------------------- validações
def validar_lip(d, som, comp_bytes):
    """Lista de problemas (vazia = ok)."""
    erros = []
    pos = [p for _, p in d['marcadores']]
    if d['nome'] != nome_bytes(som):
        erros.append('nome do som')
    if pos != sorted(pos):
        erros.append('posições não crescem')
    if pos and pos[-1] > comp_bytes:
        erros.append('última posição > duração')
    if pos and pos[0] != 0:
        erros.append('primeiro marcador != 0')
    if len(d['marcadores']) != len(d['fonemas']) + 1:
        erros.append('marcadores != fonemas + 1')
    if any(c > 0x29 for c in d['fonemas']):
        erros.append('código de fonema > 0x29')
    return erros


def densidade(d):
    return len(d['fonemas']) / (d['comprimento'] / BPS) if d['comprimento'] else 0.0


# ---------------------------------------------------------------- comandos
def cmd_extrair():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import arte
    dat, arq = arte.listar_dat(arte.JOGO + '/MASTER.DAT')
    n = 0
    for k, ent in arq.items():
        if k.startswith('SOUND/SPEECH/') and k.endswith(('.LIP', '.ACM')):
            if k.endswith('.ACM') and k[:-4] + '.LIP' not in arq:
                continue
            p = ORIG / k
            p.parent.mkdir(parents=True, exist_ok=True)
            at, off, sz, ps = ent
            # entradas com atributo 0x20 (sem compressão) trazem tamanho empacotado 0: ler_dat devolveria vazio
            p.write_bytes(dat[off:off + sz] if ps == 0 else arte.ler_dat(dat, ent))
            n += 1
    print(f'{n} arquivos em {ORIG}')


def cmd_validar_orig():
    lips = sorted(ORIG.rglob('*.LIP'))
    if not lips:
        sys.exit('rode --extrair antes')
    ruins, sem_acm, ultima_menor, dif, dens = [], 0, 0, {}, []
    for f in lips:
        b = f.read_bytes()
        try:
            d = ler_lip(b)
            assert escrever_lip(d) == b, 'ida e volta'
        except Exception as ex:
            ruins.append((f.name, str(ex)))
            continue
        pos = [p for _, p in d['marcadores']]
        if pos != sorted(pos) or len(pos) != len(d['fonemas']) + 1 or d['nome'].split(b'\0')[0].decode().upper() != f.stem.upper():
            ruins.append((f.name, 'coerência'))
        a = f.with_suffix('.ACM')
        if a.exists():
            comp = 2 * cabecalho_acm(a.read_bytes()[:12])[0]
            dif[d['comprimento'] - comp] = dif.get(d['comprimento'] - comp, 0) + 1
            if pos[-1] > comp + 1:      # o campo de comprimento do LIP vale 2*amostras+1 em 1595 de 1601
                ruins.append((f.name, f'última posição {pos[-1]} > ACM {comp}'))
            if pos[-1] < d['comprimento']:
                ultima_menor += 1
        else:
            sem_acm += 1
        dens.append(densidade(d))
    dens = np.array(dens)
    print(f'{len(lips)} LIP; ida e volta idêntica; problemas: {len(ruins)} {ruins[:5]}')
    print(f'sem ACM: {sem_acm}; comprimento do LIP - 2*amostras do ACM: {dict(sorted(dif.items())[:6])}; '
          f'último marcador < comprimento: {ultima_menor}')
    print('densidade (fonemas/s, 44100 bytes/s): média %.1f  p5 %.1f  p50 %.1f  p95 %.1f  mín %.1f  máx %.1f' % (
        dens.mean(), *np.percentile(dens, [5, 50, 95]), dens.min(), dens.max()))


def achar_texto(falas, som):
    return falas.get(som.upper(), '')


def carregar_falas(caminho):
    if not caminho or not Path(caminho).exists():
        return {}
    return {f['som'].upper(): f['texto'] for f in comum.ler_json(caminho)['falas']}


def desenhar(e, nuc, lim, d, nome, destino):
    from PIL import Image, ImageDraw
    W, H = 1400, 360
    im = Image.new('RGB', (W, H), 'white')
    dr = ImageDraw.Draw(im)
    T = max(len(e) * HOP, 0.1)
    X = lambda t: 40 + (W - 60) * t / T
    lo, hi = float(e.min()), float(e.max())
    Y = lambda v: 200 - 160 * (v - lo) / max(hi - lo, 1)
    dr.line([(X(i * HOP), Y(v)) for i, v in enumerate(e)], fill=(40, 90, 200), width=1)
    dr.line([(X(0), Y(lim)), (X(T), Y(lim))], fill=(200, 200, 200))
    for _, p, _ in nuc:
        dr.line([(X(p * HOP), 20), (X(p * HOP), 205)], fill=(230, 120, 0))
    cores = [(150, 150, 150), (30, 160, 60), (160, 160, 30), (200, 100, 150), (220, 30, 30), (120, 60, 160),
             (30, 160, 160), (240, 120, 30), (30, 30, 30)]
    pos = [p / BPS for _, p in d['marcadores']]
    for i, c in enumerate(d['fonemas']):
        q = QUADRO_DE_CODIGO[c]
        dr.rectangle([X(pos[i]), 230, max(X(pos[i + 1]) - 1, X(pos[i])), 230 + 12 + q * 12], fill=cores[q])
    dr.text((40, 4), f'{nome}  azul = energia (dB), laranja = nucleo silabico, barras = quadro da boca (0 fechada a 8)  '
            f'{len(d["fonemas"])} fonemas, {densidade(d):.1f}/s', fill='black')
    im.save(destino)


def cmd_gerar(a):
    acm_dir = Path(a.acm_dir)
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    falas = carregar_falas(a.falas or acm_dir.parent / 'falas.json')
    arqs = sorted(p for p in acm_dir.iterdir() if p.suffix.lower() in ('.acm', '.wav') and p.stem.lower() != 'bruto')
    if a.sons:
        pedidos = {s.strip().upper() for s in a.sons.split(',')}
        arqs = [p for p in arqs if p.stem.upper() in pedidos]
    orig_dir = ORIG / 'SOUND' / 'SPEECH' / a.pasta.upper() if a.pasta else None
    linhas, falhas, desenhar_n = [], 0, a.conferir
    for p in arqs:
        som = p.stem.upper()
        x, comp = ler_audio(p)
        e = envelope(x)
        texto = achar_texto(falas, som)
        ev, nuc, lim = gerar_fonemas(e, texto)
        d = montar_lip(ev, som, comp)
        erros = validar_lip(d, som, comp)
        assert escrever_lip(ler_lip(escrever_lip(d))) == escrever_lip(d)
        (saida / f'{som}.LIP').write_bytes(escrever_lip(d))
        dens_orig = ''
        if orig_dir and (orig_dir / f'{som}.LIP').exists():
            o = ler_lip((orig_dir / f'{som}.LIP').read_bytes())
            dens_orig = f'{densidade(o):.1f}'
        linhas.append((som, comp / BPS, len(nuc), len(d['fonemas']), densidade(d), dens_orig, bool(texto), erros))
        if erros:
            falhas += 1
        if desenhar_n:
            CONFERIR.mkdir(parents=True, exist_ok=True)
            desenhar(e, nuc, lim, d, som, CONFERIR / f'{som}.png')
            desenhar_n -= 1
    for l in linhas:
        print('%-10s %6.2fs  núcleos %3d  fonemas %3d  %5.1f/s  orig %-5s texto %s %s' % (
            l[0], l[1], l[2], l[3], l[4], l[5] or '-', 'sim' if l[6] else 'NÃO', l[7] or ''))
    if linhas:
        dn = np.array([l[4] for l in linhas])
        print(f'{len(linhas)} LIP em {saida}; com problema: {falhas}; densidade média {dn.mean():.1f}/s '
              f'(mín {dn.min():.1f}, máx {dn.max():.1f})')
    return falhas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--extrair', action='store_true')
    ap.add_argument('--validar-orig', action='store_true')
    ap.add_argument('--acm-dir')
    ap.add_argument('--pasta', help='pasta de fala do jogo (ex.: ARDSH); só compara com o LIP original, se extraído')
    ap.add_argument('--saida')
    ap.add_argument('--falas', help='falas.json (padrão: ../falas.json da pasta dos .ACM)')
    ap.add_argument('--sons', help='lista de sons separados por vírgula')
    ap.add_argument('--conferir', type=int, default=0, help='gera gráfico em extraido/lip/conferir/ para N falas')
    a = ap.parse_args()
    if a.extrair:
        return cmd_extrair()
    if a.validar_orig:
        return cmd_validar_orig()
    if not (a.acm_dir and a.saida):
        ap.error('use --acm-dir e --saida')
    sys.exit(1 if cmd_gerar(a) else 0)


if __name__ == '__main__':
    main()
