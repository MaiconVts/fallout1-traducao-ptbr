"""Arte do jogo: extrai FRM do MASTER.DAT, converte FRM<->PNG e gera a versão PT.
Uso (Python com numpy e PIL):
  arte.py extrair      -> extraido/arte/frm/**.FRM (+ soltos de DATA/art) e PNGs em extraido/arte/png/
  arte.py folhas       -> folhas de contato em extraido/arte/folhas/
  arte.py gerar        -> aplica traducao/arte.json, grava FRM em traducao/arte-saida/ e comparações
  arte.py achar ARQ [quadro limiar modo folga_x folga_y x0 y0 x1 y1] -> caixas de texto candidatas
  arte.py verificar    -> confere a saída (cabeçalho, área editada, PNG->FRM->PNG)
  arte.py volta        -> teste ida e volta PNG->FRM->PNG em toda a pasta INTRFACE
"""
import struct, sys, os, json, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
JOGO = os.environ.get("FALLOUT_DIR", "C:/Program Files (x86)/Steam/steamapps/common/Fallout")
EXT = os.path.join(RAIZ, "extraido", "arte")
PASTAS = ("ART/INTRFACE", "ART/SKILLDEX", "ART/INVEN", "ART/MISC", "ART/SCENERY", "ART/ITEMS")  # ajustável

def lzss(buf, packed, size):
    out = bytearray(); p = 0
    while len(out) < size and p < len(buf):
        n = struct.unpack(">h", buf[p:p+2])[0]; p += 2
        if n < 0:
            n = -n; out += buf[p:p+n]; p += n; continue
        blk = buf[p:p+n]; p += n
        ring = bytearray(b" " * 4096); r = 4078; i = 0; o = bytearray()
        while i < len(blk):
            fl = blk[i]; i += 1
            for b in range(8):
                if i >= len(blk): break
                if fl & (1 << b):
                    c = blk[i]; i += 1; o.append(c); ring[r] = c; r = (r + 1) & 4095
                else:
                    if i + 1 >= len(blk): i = len(blk); break
                    b0, b1 = blk[i], blk[i+1]; i += 2
                    off = b0 | ((b1 & 0xF0) << 4); ln = (b1 & 0x0F) + 3
                    for k in range(ln):
                        c = ring[(off + k) & 4095]; o.append(c); ring[r] = c; r = (r + 1) & 4095
        out += o
    return bytes(out[:size])

def listar_dat(caminho):
    f = open(caminho, "rb"); d = f.read(); p = 0
    nd = struct.unpack(">I", d[0:4])[0]; p = 16
    dirs = []
    for _ in range(nd):
        l = d[p]; dirs.append(d[p+1:p+1+l].decode("cp1252")); p += 1 + l
    arq = {}
    for dn in dirs:
        nf = struct.unpack(">I", d[p:p+4])[0]; p += 16
        for _ in range(nf):
            l = d[p]; nome = d[p+1:p+1+l].decode("cp1252"); p += 1 + l
            at, off, sz, ps = struct.unpack(">IIII", d[p:p+16]); p += 16
            k = (dn + "\\" + nome if dn not in (".", "") else nome).replace("\\", "/").upper()
            arq[k] = (at, off, sz, ps)
    return d, arq

def ler_dat(d, ent):
    at, off, sz, ps = ent
    raw = d[off:off+(ps if at == 0x40 else sz)]
    return lzss(raw, ps, sz) if at == 0x40 else raw[:sz]

# ---------- FRM ----------
def ler_frm(b):
    ver, fps, af, nq = struct.unpack(">IHHH", b[0:10])
    # deslocamentos X/Y por direção: 6+6 int16; tamanho de dados por direção: 6 uint32 em 0x18; 0x2E..
    xs = struct.unpack(">6h", b[10:22]); ys = struct.unpack(">6h", b[22:34])
    offs = struct.unpack(">6I", b[34:58]); tam = struct.unpack(">I", b[58:62])[0]
    dirs = []
    for dr in range(6):
        if dr > 0 and offs[dr] == offs[0]: break
        p = 62 + offs[dr]; qs = []
        for _ in range(nq):
            w, h, n, ox, oy = struct.unpack(">HHIhh", b[p:p+12]); p += 12
            px = np.frombuffer(b[p:p+w*h], np.uint8).reshape(h, w).copy(); p += w*h
            qs.append(dict(w=w, h=h, ox=ox, oy=oy, px=px))
        dirs.append(qs)
    return dict(ver=ver, fps=fps, af=af, nq=nq, xs=xs, ys=ys, offs=offs, tam=tam, dirs=dirs)

def esc_frm(f):
    corpo = bytearray(); offs = []
    for qs in f["dirs"]:
        offs.append(len(corpo))
        for q in qs:
            corpo += struct.pack(">HHIhh", q["w"], q["h"], q["w"]*q["h"], q["ox"], q["oy"]) + q["px"].tobytes()
    while len(offs) < 6: offs.append(offs[0] if len(f["dirs"]) == 1 else 0)
    cab = struct.pack(">IHHH", f["ver"], f["fps"], f["af"], f["nq"]) + struct.pack(">6h", *f["xs"]) + struct.pack(">6h", *f["ys"]) + struct.pack(">6I", *offs) + struct.pack(">I", len(corpo))
    return bytes(cab) + bytes(corpo)

_pal = None
def paleta():
    global _pal
    if _pal is None:
        p = os.path.join(EXT, "COLOR.PAL")
        raw = np.frombuffer(open(p, "rb").read()[:768], np.uint8).reshape(256, 3)
        _pal = np.minimum(raw.astype(np.int32) * 4, 255).astype(np.uint8)
    return _pal

def quadro_para_img(px):
    pal = paleta(); rgb = pal[px]
    a = np.where(px == 0, 0, 255).astype(np.uint8)  # índice 0 = transparente
    return Image.fromarray(np.dstack([rgb, a]), "RGBA")

def img_para_indices(img):
    """RGBA -> índices (alfa 0 = 0; demais: cor exata da paleta, senão a mais próxima)."""
    a = np.array(img.convert("RGBA")); pal = paleta().astype(np.int32)
    out = np.zeros(a.shape[:2], np.uint8)
    flat = a[..., :3].reshape(-1, 3).astype(np.int32)
    cores, inv = np.unique(flat, axis=0, return_inverse=True)
    mapa = np.zeros(len(cores), np.uint8)
    for i, c in enumerate(cores):
        d = ((pal[1:] - c) ** 2).sum(1); mapa[i] = d.argmin() + 1
    out = mapa[inv.reshape(-1)].reshape(a.shape[:2])
    out[a[..., 3] < 128] = 0
    return out

# ---------- comandos ----------
def todos_frm():
    """dict nome-lógico -> bytes, do MASTER.DAT e dos soltos em DATA/art (estes têm prioridade)."""
    d, arq = listar_dat(os.path.join(JOGO, "MASTER.DAT"))
    res = {}
    for k, e in arq.items():
        if k.endswith(".FRM") and k.startswith(PASTAS):
            res[k] = ler_dat(d, e)
    for p in glob.glob(os.path.join(JOGO, "DATA", "art", "**", "*.*"), recursive=True):
        if p.lower().endswith(".frm"):
            rel = os.path.relpath(p, os.path.join(JOGO, "DATA")).replace("\\", "/").upper()
            res[rel] = open(p, "rb").read()
    return d, arq, res

def cmd_extrair():
    d, arq, res = todos_frm()
    os.makedirs(EXT, exist_ok=True)
    pal = [k for k in arq if k.endswith("COLOR.PAL")][0]
    open(os.path.join(EXT, "COLOR.PAL"), "wb").write(ler_dat(d, arq[pal]))
    for k, b in res.items():
        dst = os.path.join(EXT, "frm", k); os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(b)
        try:
            f = ler_frm(b)
            png = os.path.join(EXT, "png", k[:-4] + "_f%d.png"); os.makedirs(os.path.dirname(png), exist_ok=True)
            for i, q in enumerate(f["dirs"][0]):
                quadro_para_img(q["px"]).save(png % i)
        except Exception as ex:
            print("falha", k, ex)
    print(len(res), "FRM")

def cmd_folhas(pastas=("ART/INTRFACE", "ART/SKILLDEX", "ART/MISC"), cel=(256, 128), cols=6, lin=8):
    """Folhas de contato: quadro 0 de cada FRM (rótulo = nome e dimensões)."""
    out = os.path.join(EXT, "folhas"); os.makedirs(out, exist_ok=True)
    fonte = ImageFont.load_default()
    for pasta in pastas:
        arqs = sorted(glob.glob(os.path.join(EXT, "frm", *pasta.split("/"), "*")))
        arqs = [a for a in arqs if a.lower().endswith(".frm")]
        por = cols * lin; nome = pasta.split("/")[-1]
        for n in range(0, len(arqs), por):
            folha = Image.new("RGB", (cols * cel[0], lin * (cel[1] + 14)), (40, 40, 60))
            dr = ImageDraw.Draw(folha)
            for k, a in enumerate(arqs[n:n+por]):
                f = ler_frm(open(a, "rb").read()); q = f["dirs"][0][0]
                im = quadro_para_img(q["px"])
                esc = min(cel[0] / q["w"], cel[1] / q["h"], 4)
                if esc >= 1: esc = int(esc)
                im = im.resize((max(1, int(q["w"] * esc)), max(1, int(q["h"] * esc))), Image.NEAREST if esc >= 1 else Image.LANCZOS)
                x = (k % cols) * cel[0]; y = (k // cols) * (cel[1] + 14)
                folha.paste(im, (x, y + 14), im)
                dr.text((x + 2, y + 1), "%s %dx%d q%d" % (os.path.basename(a), q["w"], q["h"], f["nq"]), fill=(255, 255, 0), font=fonte)
            folha.save(os.path.join(out, "%s_%02d.png" % (nome, n // por)))
    print("folhas em", out)

# ---------- texto ----------
FONTES = {"impact": "C:/Windows/Fonts/impact.ttf", "negrito": "C:/Windows/Fonts/arialbd.ttf",
          "preto": "C:/Windows/Fonts/ariblk.ttf", "bahn": "C:/Windows/Fonts/bahnschrift.ttf"}
ARTE_JSON = os.path.join(RAIZ, "traducao", "arte.json")
SAIDA = os.path.join(RAIZ, "traducao", "arte-saida")

OURO = np.zeros(256, bool); OURO[56:68] = True; OURO[80:83] = True   # rampas dourada e oliva do texto da arte

def mascara_texto(px, caixa, modo="cor", limiar=32):
    """Máscara do texto original dentro da caixa [x,y,w,h].
    modo: 'transp' = tudo que não é índice 0; 'cor' = rampas douradas/olivas; 'escuro'/'claro' = soma RGB <=/>= limiar."""
    x, y, w, h = caixa
    sub = px[y:y+h, x:x+w]
    if modo == "transp":
        return sub != 0
    if modo == "claro":
        return (paleta()[sub].astype(int).sum(-1) >= limiar) & (sub != 0)
    if modo == "escuro":
        return (paleta()[sub].astype(int).sum(-1) <= limiar) & (sub != 0)
    return OURO[sub]

def preencher(px, caixa, m, expandir=1):
    """Apaga o texto: cada pixel da máscara (dilatada) copia o vizinho de fundo mais próximo."""
    from scipy import ndimage
    x, y, w, h = caixa
    sub = px[y:y+h, x:x+w]
    if m.any() and expandir:
        m = ndimage.binary_dilation(m, iterations=expandir)
    if not m.any(): return sub
    if (sub[~m] == 0).all() or (~m).sum() == 0:
        sub[m] = 0; return sub
    _, (iy, ix) = ndimage.distance_transform_edt(m, return_indices=True)
    sub[:] = sub[iy, ix]
    return sub

def render_texto(txt, H, Wmax, fonte="negrito", espessura=110, compressao_min=0.6):
    """Devolve (bool[h,w], linha_base) com o texto em altura de maiúscula H, comprimido para caber em Wmax."""
    S = 160
    f = ImageFont.truetype(FONTES.get(fonte, fonte), S)
    cap = f.getbbox("H")[3] - f.getbbox("H")[1]
    big = Image.new("L", (int(f.getlength(txt)) + 40, S * 2), 0)
    ImageDraw.Draw(big).text((20, int(S * 1.3)), txt, font=f, fill=255, anchor="ls")
    bb = big.getbbox()
    big = big.crop((bb[0], 0, bb[2], S * 2))
    fator = H / cap
    wn = big.width * fator
    sx = 1.0
    if wn > Wmax:
        sx = Wmax / wn
        if sx < compressao_min:           # comprime menos e reduz a altura
            fator = fator * (Wmax / wn) / compressao_min; sx = compressao_min
    nw = max(1, round(big.width * fator * sx)); nh = max(1, round(S * 2 * fator))
    img = big.resize((nw, nh), Image.LANCZOS)
    base = round(S * 1.3 * fator)
    return np.array(img) >= espessura, base

def aplicar(px, e):
    """Troca o texto da entrada e em px (modifica no lugar). Devolve o dicionário de diagnóstico."""
    x, y, w, h = e["caixa"]
    modo = e.get("modo", "cor"); lim = e.get("limiar", 32)
    m = mascara_texto(px, e["caixa"], modo, lim)
    if not m.any():
        return {"erro": "texto nao encontrado na caixa"}
    ys, xs = np.where(m); mx0, mx1, my0, my1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    H = e.get("altura") or (my1 - my0)
    cores = px[y:y+h, x:x+w][m]
    px[y:y+h, x:x+w] = preencher(px, e["caixa"], m, e.get("expandir", 1))
    bits, base = render_texto(e["pt"], H, e.get("largura_max", w), e.get("fonte", "negrito"), e.get("espessura", 110))
    bh, bw = bits.shape
    al = e.get("alinhar", "centro")
    if al == "esq": ox = mx0
    elif al == "dir": ox = mx1 - bw
    else: ox = (mx0 + mx1 - bw) // 2
    ox = int(min(max(ox, 0), w - bw)); oy = my1 - base + e.get("dy", 0)
    rng = np.random.default_rng(1)
    if len(cores) == 0: cores = np.array([200])
    H_img, W_img = px.shape
    for j in range(bh):
        for i in range(bw):
            yy, xx = y + oy + j, x + ox + i      # o texto pode passar da caixa na vertical (acentos)
            if bits[j, i] and 0 <= yy < H_img and 0 <= xx < W_img:
                px[yy, xx] = cores[rng.integers(len(cores))]
    return {"orig": [int(mx0), int(my0), int(mx1 - mx0), int(my1 - my0)], "novo": [ox, oy, bw, bh]}

def carregar_frm(arq):
    """Lê o FRM extraído (arquivo lógico tipo ART/INTRFACE/XXX.FRM)."""
    for p in (os.path.join(EXT, "frm", *arq.split("/")),):
        if os.path.exists(p): return ler_frm(open(p, "rb").read())
    base = os.path.dirname(os.path.join(EXT, "frm", *arq.split("/"))); nome = os.path.basename(arq).lower()
    for n in os.listdir(base):
        if n.lower() == nome: return ler_frm(open(os.path.join(base, n), "rb").read())
    raise FileNotFoundError(arq)

def cmd_achar(arq, quadro=0, limiar=32, modo="cor", folga_x=5, folga_y=1, x0=0, y0=0, x1=0, y1=0):
    """Lista blocos de texto candidatos (caixas) num FRM, para preencher arte.json."""
    from scipy import ndimage
    f = carregar_frm(arq); px = f["dirs"][0][int(quadro)]["px"]
    x0, y0, x1, y1 = int(x0), int(y0), int(x1) or px.shape[1], int(y1) or px.shape[0]
    m = np.zeros(px.shape, bool)
    m[y0:y1, x0:x1] = mascara_texto(px, [x0, y0, x1 - x0, y1 - y0], modo, int(limiar))
    d = ndimage.binary_dilation(m, structure=np.ones((2*int(folga_y)+1, 2*int(folga_x)+1)))
    lab, n = ndimage.label(d)
    res = []
    for i, sl in enumerate(ndimage.find_objects(lab)):
        mm = m[sl]; 
        if mm.sum() < 6: continue
        ys, xs = np.where(mm)
        res.append((sl[0].start + ys.min(), sl[1].start + xs.min(), xs.max() - xs.min() + 1, ys.max() - ys.min() + 1, int(mm.sum())))
    for y, x, w, h, c in sorted(res): print("x=%d y=%d w=%d h=%d  px=%d" % (x, y, w, h, c))

def cmd_gerar(filtro=None):
    ents = json.load(open(ARTE_JSON, encoding="utf8"))
    por = {}
    for e in ents: por.setdefault((e["arquivo"], e.get("quadro", 0)), []).append(e)
    os.makedirs(SAIDA, exist_ok=True)
    comp = os.path.join(EXT, "comparar"); os.makedirs(comp, exist_ok=True)
    feitos = set(); erros = 0
    for (arq, q), es in sorted(por.items()):
        if filtro and filtro.upper() not in arq.upper(): continue
        f = carregar_frm(arq); px = f["dirs"][0][q]["px"]; antes = px.copy()
        for e in es:
            r = aplicar(px, e)
            if "erro" in r: print("ERRO", arq, e["en"], r["erro"]); erros += 1
        dst = os.path.join(SAIDA, *arq.split("/")); os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(esc_frm(f))
        a, d = quadro_para_img(antes).convert("RGB"), quadro_para_img(px).convert("RGB")
        esc = 2 if a.width <= 400 else 1
        a, d = [i.resize((i.width * esc, i.height * esc), Image.NEAREST) for i in (a, d)]
        lado = Image.new("RGB", (a.width * 2 + 8, a.height), (255, 0, 255)); lado.paste(a, (0, 0)); lado.paste(d, (a.width + 8, 0))
        lado.save(os.path.join(comp, os.path.basename(arq)[:-4] + "_q%d.png" % q)); feitos.add(arq)
    print(len(feitos), "FRM gerados;", erros, "erros")

def cmd_verificar():
    """Confere a saída: cabeçalho igual, mesmo tamanho, só mudam pixels dentro das caixas (+ folga vertical p/ acentos),
    e PNG -> FRM -> PNG idêntico em cada quadro gerado."""
    ents = json.load(open(ARTE_JSON, encoding="utf8")); ok = 0; mal = 0
    for arq in sorted({e["arquivo"] for e in ents}):
        orig = carregar_frm(arq); b = open(os.path.join(SAIDA, *arq.split("/")), "rb").read(); nov = ler_frm(b)
        o, n = orig["dirs"][0][0]["px"], nov["dirs"][0][0]["px"]
        livre = np.zeros(o.shape, bool)
        for e in ents:
            if e["arquivo"] == arq:
                x, y, w, h = e["caixa"]; livre[max(0, y-12):y+h+12, x:x+w] = True
        fora = (o != n) & ~livre
        cab = esc_frm(orig)[:62] == b[:62]
        png = np.array_equal(np.array(quadro_para_img(img_para_indices(quadro_para_img(n)))), np.array(quadro_para_img(n)))
        if cab and o.shape == n.shape and not fora.any() and png: ok += 1
        else: mal += 1; print("PROBLEMA", arq, cab, o.shape == n.shape, int(fora.sum()), png)
    print("verificados ok:", ok, " com problema:", mal)

def cmd_volta():
    """Ida e volta: FRM -> PNG -> FRM -> PNG; as duas PNGs devem ser idênticas, e o FRM refeito reabre."""
    ok = bad = 0
    for p in sorted(glob.glob(os.path.join(EXT, "frm", "ART", "INTRFACE", "*"))):
        b = open(p, "rb").read(); f = ler_frm(b)
        for q in f["dirs"][0]:
            im1 = quadro_para_img(q["px"]); q2 = dict(q); q2["px"] = img_para_indices(im1)
            if np.array_equal(np.array(quadro_para_img(q2["px"])), np.array(im1)): ok += 1
            else: bad += 1
        if ler_frm(esc_frm(f))["dirs"][0][0]["px"].shape != f["dirs"][0][0]["px"].shape: bad += 1
    print("PNG->FRM->PNG identico em", ok, "quadros; diferentes:", bad)

if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    a = sys.argv[2:]
    {"extrair": cmd_extrair, "folhas": cmd_folhas, "volta": cmd_volta, "verificar": cmd_verificar, "achar": cmd_achar, "gerar": cmd_gerar}.get(c, lambda *x: print(__doc__))(*a)
