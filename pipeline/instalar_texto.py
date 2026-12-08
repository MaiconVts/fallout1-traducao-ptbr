"""Instala a tradução no jogo.

Uso: python pipeline/instalar_texto.py [--idioma]
  1. monta todos os .msg/.sve/.txt (traducao/saida/), falhando se algum não montar;
  2. valida tudo com pipeline/validar_msg.py (falha se houver erro);
  3. copia traducao/saida/ e traducao/extra/ (QUOTES.TXT, CREDITS.TXT) para <jogo>/DATA/TEXT/PORTUGUESE/;
  4. com --idioma, troca language=... por language=portuguese no fallout.cfg (preserva CRLF).
Pasta do jogo: FALLOUT_DIR (padrão: a da Steam).
"""
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comum import JOGO, REPO

PY = sys.executable


def main():
    if subprocess.run([PY, str(REPO / 'pipeline' / 'msg_json.py'), 'montar', '--todos']).returncode:
        sys.exit('montagem falhou')
    v = subprocess.run([PY, str(REPO / 'pipeline' / 'validar_msg.py'), str(REPO / 'traducao' / 'saida'), '--sem-aviso-igual', '--so-erros'],
                       capture_output=True, text=True, encoding='utf8')
    print(v.stdout.strip().splitlines()[-1] if v.stdout.strip() else v.stderr)
    if v.returncode:
        sys.exit('validador achou erros:\n' + v.stdout[-3000:])
    dest = JOGO / 'DATA' / 'TEXT' / 'PORTUGUESE'
    n = 0
    for base in (REPO / 'traducao' / 'saida', REPO / 'traducao' / 'extra'):
        if not base.exists():
            continue
        for f in base.rglob('*'):
            if f.is_file():
                alvo = dest / f.relative_to(base)
                alvo.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, alvo); n += 1
    print(f'{n} arquivos copiados para {dest}')
    if '--idioma' in sys.argv:
        cfg = JOGO / 'fallout.cfg'
        b = cfg.read_bytes()
        linhas = b.split(b'\n')
        trocou = False
        for i, l in enumerate(linhas):
            if l.strip().lower().startswith(b'language='):
                linhas[i] = b'language=portuguese' + (b'\r' if l.endswith(b'\r') else b''); trocou = True
        if not trocou:
            sys.exit('linha language= não achada no fallout.cfg')
        cfg.write_bytes(b'\n'.join(linhas))
        print('fallout.cfg: language=portuguese')


if __name__ == '__main__':
    main()
