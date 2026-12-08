"""Fila da dublagem: gera o áudio bruto de cada personagem, inteiro, num pedido, sozinho e sem supervisão.

Uso: python pipeline/dublar_fila.py [--listar] [--so <pasta>]
- ordem do jogo (FILA abaixo); um personagem = um pedido = um modelo;
- uma chamada por vez, 60 s entre pedidos, rodízio fixo das chaves (~/.config/gemini/api-1.key, api-2.key);
- no primeiro 429: anota, dorme até 05:10 de Brasília (volta da cota) e retoma do mesmo personagem;
- retoma de onde parou (dublagem/fila-estado.json); o que já tem WAV não é refeito;
- saída: dublagem/<pasta>/bruto.wav + métricas em dublagem/fila-estado.json e dublagem/fila.log.
Áudio curto demais para o texto (menos de 60% do esperado) fica marcado "suspeito" para conferência
(nunca refaz sozinho: refazer é decisão, e é o personagem inteiro).
A chave vai só no ambiente do subprocesso; nunca é impressa nem gravada.
"""
import datetime as dt
import json
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DUB = RAIZ / 'dublagem'
ESTADO = DUB / 'fila-estado.json'
LOG = DUB / 'fila.log'
CHAVES = [Path.home() / '.config' / 'gemini' / n for n in ('api-1.key', 'api-2.key')]
M38 = 'gemini-3.8-flash-tts'
# (pasta, ficha, modelo) na ordem do jogo
FILA = [('narrador', 'narrador', M38), ('overseer', 'overseer', M38), ('aradesh', 'aradesh', M38),
        ('tandi', 'tandi', M38), ('killian', 'killian', M38), ('gizmo', 'gizmo', M38), ('butch', 'butch', M38),
        ('decker', 'decker', M38), ('loxley', 'loxley', M38), ('harold', 'harold', M38), ('set', 'set', M38),
        ('harry', 'harry', M38), ('cabbot', 'cabbot', M38), ('rhombus', 'rhombus', M38), ('vree', 'vree', M38),
        ('maxson', 'maxson', M38), ('nicole', 'nicole', M38), ('lieutenant', 'lieutenant', M38), ('jain', 'jain', M38),
        ('laura', 'laura', M38), ('morpheus', 'morpheus', M38), ('master', 'master', M38)]
INTERVALO = 60


def log(msg):
    linha = f'{dt.datetime.now():%Y-%m-%d %H:%M:%S} {msg}'
    print(linha, flush=True)
    with open(LOG, 'a', encoding='utf8') as f:
        f.write(linha + '\n')


def dormir_ate_cota():
    agora = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3)))
    alvo = agora.replace(hour=5, minute=10, second=0, microsecond=0)
    if alvo <= agora:
        alvo += dt.timedelta(days=1)
    s = (alvo - agora).total_seconds()
    log(f'cota esgotada (429): dormindo {s / 3600:.1f} h, até {alvo:%d/%m %H:%M} de Brasília')
    time.sleep(s)


def main():
    estado = json.load(open(ESTADO, encoding='utf8')) if ESTADO.exists() else {}
    fila = FILA
    if '--so' in sys.argv:
        fila = [x for x in FILA if x[0] == sys.argv[sys.argv.index('--so') + 1]]
    if '--listar' in sys.argv:
        for i, (p, f, m) in enumerate(FILA, 1):
            fl = json.load(open(DUB / p / 'falas.json', encoding='utf8'))['falas']
            w = sum(len(x['texto'].split()) for x in fl)
            print(f'{i:2} {p:16} {m:22} {len(fl):3} falas {w:5} palavras ~{w / 140:4.1f} min  {estado.get(p, {}).get("status", "a gerar")}')
        return
    chaves = [c for c in CHAVES if c.exists() and c.read_text(encoding='utf8').strip()]
    if not chaves:
        sys.exit('nenhuma chave em ~/.config/gemini/')
    vez = estado.get('_proxima_chave', 0)
    primeiro = True
    for pasta, ficha, modelo in fila:
        saida = DUB / pasta / 'bruto.wav'
        if saida.exists() and estado.get(pasta, {}).get('status') in ('ok', 'suspeito'):
            continue
        while True:
            if not primeiro:
                time.sleep(INTERVALO)
            primeiro = False
            k = vez % len(chaves)
            env = dict(__import__('os').environ, GEMINI_API_KEY=chaves[k].read_text(encoding='utf8').strip())
            log(f'{pasta}: pedindo ({modelo}, chave {chaves[k].name})')
            r = subprocess.run([sys.executable, str(RAIZ / 'pipeline' / 'gerar_voz.py'), str(DUB / pasta / 'falas.json'),
                                ficha, modelo, str(saida)], capture_output=True, text=True, encoding='utf8', env=env)
            vez += 1; estado['_proxima_chave'] = vez % len(chaves)
            if r.returncode == 0:
                met = json.loads(r.stdout.strip().splitlines()[-1])
                esperado = met['palavras'] / 2.3
                met['status'] = 'ok' if met['audio_s'] >= 0.6 * esperado else 'suspeito'
                met['chave'] = chaves[k].name; met['quando'] = f'{dt.datetime.now():%Y-%m-%d %H:%M}'
                estado[pasta] = met
                json.dump(estado, open(ESTADO, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
                log(f'{pasta}: {met["status"]}, {met["audio_s"]} s de áudio ({met["falas"]} falas) em {met["geracao_s"]} s')
                break
            erro = (r.stderr or r.stdout).strip()[-400:]
            json.dump(estado, open(ESTADO, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
            if '429' in erro or 'RESOURCE_EXHAUSTED' in erro:
                log(f'{pasta}: 429 na chave {chaves[k].name}')
                dormir_ate_cota()
                primeiro = True
                continue
            tent = estado.setdefault(pasta, {}).get('falhas', 0) + 1
            estado[pasta]['falhas'] = tent; estado[pasta]['status'] = 'falhou'; estado[pasta]['erro'] = erro
            json.dump(estado, open(ESTADO, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
            log(f'{pasta}: falhou ({tent}x): {erro}')
            if tent >= 2:
                log(f'{pasta}: desisto por agora, segue a fila')
                break
    log('fila terminada: ' + ', '.join(f'{p}={estado.get(p, {}).get("status", "?")}' for p, _, _ in FILA))


if __name__ == '__main__':
    main()
