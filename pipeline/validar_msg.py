#!/usr/bin/env python3
"""Validador de arquivos .msg traduzidos contra o inglês original (Fallout 1).

Uso:
  python pipeline/validar_msg.py <traduzido.msg | pasta> [--en <ingles.msg | pasta>]
                                 [--sem-aviso-igual] [--so-erros]
Sem --en, o inglês é achado em extraido/TEXT/ENGLISH/ pelo caminho relativo a
partir da pasta DIALOG, GAME ou CUTS (ex.: .../PORTUGUESE/DIALOG/X.MSG).
Saída: "arquivo:linha: ERRO|AVISO [fala N] mensagem". Código de saída 1 se houver ERRO.

Formato MSG: entrada = {número}{som}{texto}, cp1252, texto pode ter várias linhas.
Linhas que começam (fora das chaves) com '#' ou '//' são comentário até o fim da
linha. Números podem repetir no inglês (COMBATAI, OBJ_DUDE, MORPH...), então a
conferência usa "n-ésima ocorrência do número". Textos são comparados com os
espaços/quebras de linha normalizados. Arquivos .SVE/.TXT de CUTS ("N:texto" por
linha) são tratados como entradas sem som.

ERROS
 1. Conjunto e ordem dos números de fala iguais ao inglês (faltando, sobrando,
    duplicada a mais, ordem diferente).
 2. Campo de som idêntico ao inglês.
 3. Exatamente 3 grupos {} por entrada; sem '{' ou '}' soltos (texto solto sem chaves
    fora de entrada é aviso: o inglês tem linhas '=====' em OBJ_DUDE.MSG).
 4. Codificação: decodifica em cp1252 sem erro (0x81,0x8D,0x8F,0x90,0x9D são
    indefinidos); arquivo em UTF-8 é rejeitado (lista os caracteres fora de cp1252).
 5. Texto vazio onde o inglês não é vazio.
 7. Marcadores iguais ao inglês em quantidade: %s %d etc., '$', '@', '^', '#', '&',
    '\\n' literal (erro); '[' ']' '<' '>' (aviso, pois podem ser tradução de rótulo).
 8. Rótulos curtos (inglês <= 20 caracteres) em GAME/{INTRFACE, OPTIONS, PIPBOY,
    SKILL, STAT, TRAIT, PERK, EDITOR, LSGAME, DBOX, SKILLDEX, INVENTRY, WORLDMAP}:
    erro se len(pt) > max(len_en*1.4, len_en+6). Nos demais textos: aviso se
    len(pt) > max(len_en*1.6, len_en+20).
AVISOS
 4b. Caracteres cp1252 de 0x80-0x9F (aspas curvas, travessão, reticências, •) que o
     inglês do mesmo arquivo não usa: a fonte do jogo pode não ter o glifo.
 6.  Texto idêntico ao inglês (não traduzido), salvo sem letras ou nome curto
     (até 3 palavras iniciadas em maiúscula). Desligue com --sem-aviso-igual.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INGLES = RAIZ / "extraido" / "TEXT" / "ENGLISH"
PASTAS = ("DIALOG", "GAME", "CUTS")
ROTULOS = {"INTRFACE", "OPTIONS", "PIPBOY", "SKILL", "STAT", "TRAIT", "PERK", "EDITOR",
           "LSGAME", "DBOX", "SKILLDEX", "INVENTRY", "WORLDMAP"}
EXT = {".msg", ".sve", ".txt"}
MARC_ERRO = [r"%\w", r"\$", r"@", r"\^", r"#", r"&", r"\\n"]
MARC_AVISO = [r"\[", r"\]", r"<", r">"]


class Entrada:
    __slots__ = ("num", "som", "texto", "linha")

    def __init__(self, num, som, texto, linha):
        self.num, self.som, self.texto, self.linha = num, som, texto, linha


def norm(t):
    return " ".join(t.split())


def ler(caminho, rel):
    """Devolve (texto decodificado, lista de (linha, nivel, msg) de codificação)."""
    b = Path(caminho).read_bytes()
    msgs = []
    if b.startswith(b"\xef\xbb\xbf"):
        msgs.append((1, "ERRO", "BOM UTF-8 no início do arquivo"))
        b = b[3:]
    if any(x > 127 for x in b):
        try:
            u = b.decode("utf-8")
        except UnicodeDecodeError:
            u = None
        if u is not None:
            fora = sorted({c for c in u if ord(c) > 127 and not _em_cp1252(c)})
            msgs.append((1, "ERRO", "arquivo está em UTF-8, não cp1252"
                         + (f"; fora de cp1252: {' '.join(fora)}" if fora else "")))
            return u, msgs
    try:
        return b.decode("cp1252"), msgs
    except UnicodeDecodeError as e:
        msgs.append((1, "ERRO", f"não decodifica em cp1252 (byte 0x{b[e.start]:02X} "
                                f"na posição {e.start}, linha {b[:e.start].count(10) + 1})"))
        return b.decode("cp1252", "replace"), msgs


def _em_cp1252(c):
    try:
        c.encode("cp1252")
        return True
    except UnicodeEncodeError:
        return False


def parse_msg(s, erros):
    """Devolve lista de Entrada; erros recebe (linha, msg)."""
    ents = []
    i, n = 0, len(s)
    linha = 1

    def ate_eol(j):
        k = s.find("\n", j)
        return n if k < 0 else k

    def grupo(j, l0):
        """s[j]=='{'. Devolve (conteúdo, fim após '}', linha final) ou None se não fechar."""
        k = j + 1
        achou = False
        while k < n and s[k] != "}":
            if s[k] == "{" and not achou:
                erros.append((l0 + s.count("\n", j, k), "'{' solto dentro do texto"))
                achou = True
            k += 1
        if k >= n:
            return None
        return s[j + 1:k], k + 1

    while i < n:
        c = s[i]
        if c == "\n":
            linha += 1
            i += 1
        elif c.isspace():
            i += 1
        elif c == "#" or s.startswith("//", i):
            i = ate_eol(i)
        elif c == "{":
            l0 = linha
            g1 = grupo(i, linha)
            if g1 is None:
                erros.append((l0, "chave '{' sem fechar"))
                break
            num, j = g1
            linha += s.count("\n", i, j)
            if not re.fullmatch(r"\s*\d+\s*", num):
                erros.append((l0, f"grupo {{{num[:30]}}} fora de entrada (não é número; 4º grupo ou chave solta?)"))
                i = j
                continue
            gs = []
            ok = True
            for _ in range(2):
                m = re.compile(r"\s*").match(s, j)
                if m.end() >= n or s[m.end()] != "{":
                    erros.append((l0, f"fala {num.strip()}: menos de 3 grupos {{}}"))
                    ok = False
                    break
                linha += s.count("\n", j, m.end())
                g = grupo(m.end(), linha)
                if g is None:
                    erros.append((l0, f"fala {num.strip()}: chave sem fechar"))
                    ok = False
                    break
                gs.append(g[0])
                linha += s.count("\n", m.end(), g[1])
                j = g[1]
            if not ok:
                i = j
                continue
            ents.append(Entrada(int(num), gs[0], gs[1], l0))
            i = j
        else:
            k = ate_eol(i)
            resto = s[i:k].strip()
            if "}" in resto:
                erros.append((linha, f"'}}' solto fora de entrada: {resto[:40]!r}"))
            else:
                erros.append((linha, f"AVISO:texto solto fora das chaves: {resto[:40]!r}"))
            i = k
    return ents


def parse_linhas(s):
    """CUTS: 'N:texto' por linha; linha sem número vira entrada numerada pela posição."""
    ents = []
    for k, l in enumerate(s.splitlines(), 1):
        if not l.strip():
            continue
        m = re.match(r"\s*(\d+):(.*)$", l)
        ents.append(Entrada(int(m.group(1)), "", m.group(2), k) if m
                    else Entrada(len(ents) + 1, "", l, k))
    return ents


def carregar(caminho, rel=None):
    s, msgs = ler(caminho, rel)
    erros = []
    if Path(caminho).suffix.lower() == ".msg":
        ents = parse_msg(s, erros)
    else:
        ents = parse_linhas(s)
    return s, ents, msgs, erros


def achar_ingles(trad, base_trad, en_arg):
    """Caminho do inglês correspondente, ou None."""
    trad = Path(trad)
    if en_arg is not None:
        en = Path(en_arg)
        if en.is_file():
            return en
        cand = []
        if base_trad is not None:
            cand.append(en / trad.relative_to(base_trad))
        cand.append(en / rel_padrao(trad))
        cand.append(en / trad.name)
        raiz = en
    else:
        cand = [INGLES / rel_padrao(trad)]
        raiz = INGLES
    for c in cand:
        r = _sem_caixa(c, raiz)
        if r:
            return r
    return None


def rel_padrao(p):
    partes = Path(p).parts
    for k in range(len(partes) - 1, -1, -1):
        if partes[k].upper() in PASTAS:
            return Path(*partes[k:])
    return Path(Path(p).name)


def _sem_caixa(c, raiz):
    if c.is_file():
        return c
    try:
        rel = c.relative_to(raiz)
    except ValueError:
        return None
    atual = raiz
    for parte in rel.parts:
        if not atual.is_dir():
            return None
        ach = [x for x in atual.iterdir() if x.name.upper() == parte.upper()]
        if not ach:
            return None
        atual = ach[0]
    return atual if atual.is_file() else None


def validar(trad, en_path, rel, opts):
    """Devolve lista de (linha, nivel, msg)."""
    out = []
    s, ents, msgs, erros = carregar(trad)
    out += msgs
    out += [(l, "AVISO", m[6:]) if m.startswith("AVISO:") else (l, "ERRO", m) for l, m in erros]
    es, een, _, _ = carregar(en_path)
    # 1. números, conjunto e ordem
    tn = [e.num for e in ents]
    en_n = [e.num for e in een]
    ct, ce = Counter(tn), Counter(en_n)
    falta = sorted((ce - ct).elements())
    sobra = sorted((ct - ce).elements())
    if falta:
        out.append((1, "ERRO", f"{len(falta)} fala(s) faltando: {_lista(falta)}"))
    resta = Counter(sobra)
    for e in reversed(ents):
        if resta[e.num] > 0:
            resta[e.num] -= 1
            out.append((e.linha, "ERRO", f"[fala {e.num}] sobrando ou duplicada a mais que o inglês"))
    if not falta and not sobra and tn != en_n:
        k = next(i for i, (a, b) in enumerate(zip(tn, en_n)) if a != b)
        out.append((ents[k].linha, "ERRO", f"ordem diferente do inglês: posição {k + 1} tem fala "
                                           f"{tn[k]}, inglês tem {en_n[k]}"))
    # pareamento pela n-ésima ocorrência
    idx = {}
    for e in een:
        idx.setdefault(e.num, []).append(e)
    vistos = Counter()
    rotulo_arq = rel is not None and rel.parent.name.upper() == "GAME" and rel.stem.upper() in ROTULOS
    usados_hi = set(c for c in es if 0x80 <= ord(c) <= 0x9F or ord(c) > 0xFF)
    avis_hi = Counter()
    for e in ents:
        lst = idx.get(e.num, [])
        k = vistos[e.num]
        vistos[e.num] += 1
        if k >= len(lst):
            continue
        o = lst[k]
        tag = f"[fala {e.num}]"
        if e.som != o.som:
            out.append((e.linha, "ERRO", f"{tag} som diferente: {e.som!r} (inglês {o.som!r})"))
        te, to = norm(e.texto), norm(o.texto)
        if not te and to:
            out.append((e.linha, "ERRO", f"{tag} texto vazio (inglês não é vazio)"))
            continue
        for c in te:
            if (0x80 <= ord(c) <= 0x9F or ord(c) > 0xFF) and c not in usados_hi:
                avis_hi[c] += 1
        if not opts.sem_aviso_igual and te == to and _tem_texto(te):
            out.append((e.linha, "AVISO", f"{tag} não traduzido (igual ao inglês)"))
        for pad in MARC_ERRO + MARC_AVISO:
            a, b = len(re.findall(pad, te)), len(re.findall(pad, to))
            if a != b:
                nivel = "ERRO" if pad in MARC_ERRO else "AVISO"
                out.append((e.linha, nivel, f"{tag} marcador {pad.replace(chr(92), '')!r}: "
                                            f"{a} na tradução, {b} no inglês"))
        lo, lt = len(to), len(te)
        if rotulo_arq and lo <= 20:
            lim = max(lo * 1.4, lo + 6)
            if lt > lim:
                out.append((e.linha, "ERRO", f"{tag} rótulo longo demais: {lt} caracteres "
                                             f"(inglês {lo}, limite {lim:.0f}): {te[:40]!r}"))
        elif lo > 0 and lt > max(lo * 1.6, lo + 20):
            out.append((e.linha, "AVISO", f"{tag} texto bem maior que o inglês: {lt} vs {lo}"))
    for c, q in avis_hi.items():
        out.append((1, "AVISO", f"caractere {c!r} (U+{ord(c):04X}) usado {q}x e ausente no inglês "
                                f"deste arquivo; a fonte do jogo pode não ter o glifo"))
    return out


def _tem_texto(t):
    if not re.search(r"[A-Za-zÀ-ÿ]", t):
        return False
    pal = t.split()
    if len(pal) <= 3 and all(p[:1].isupper() or not p[:1].isalpha() for p in pal) and len(t) <= 30:
        return False
    return True


def _lista(nums, lim=15):
    r = ", ".join(map(str, nums[:lim]))
    return r + (f" ... (+{len(nums) - lim})" if len(nums) > lim else "")


def main():
    ap = argparse.ArgumentParser(description="Valida .msg traduzido contra o inglês")
    ap.add_argument("alvo")
    ap.add_argument("--en", default=None)
    ap.add_argument("--sem-aviso-igual", action="store_true")
    ap.add_argument("--so-erros", action="store_true", help="não imprime avisos")
    opts = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    alvo = Path(opts.alvo)
    if alvo.is_dir():
        arqs = sorted(p for p in alvo.rglob("*") if p.is_file() and p.suffix.lower() in EXT
                      and (p.suffix.lower() == ".msg" or p.parent.name.upper() == "CUTS"))
        base = alvo
    else:
        arqs, base = [alvo], None
    if not arqs:
        print("nenhum arquivo .msg/.sve/.txt encontrado")
        return 1
    ne = na = 0
    arq_ruins = 0
    for p in arqs:
        en = achar_ingles(p, base, opts.en)
        if en is None:
            if p.suffix.lower() == ".msg":
                print(f"{p}: ERRO sem inglês correspondente")
                ne += 1
            continue
        rel = rel_padrao(p)
        res = validar(p, en, rel, opts)
        e = [r for r in res if r[1] == "ERRO"]
        a = [r for r in res if r[1] == "AVISO"]
        ne += len(e)
        na += len(a)
        arq_ruins += bool(e)
        for l, nv, m in sorted(res, key=lambda r: r[0]):
            if nv == "AVISO" and opts.so_erros:
                continue
            print(f"{p}:{l}: {nv} {m}")
    print(f"\n{len(arqs)} arquivo(s), {arq_ruins} com erro, {ne} erro(s), {na} aviso(s)")
    return 1 if ne else 0


if __name__ == "__main__":
    sys.exit(main())
