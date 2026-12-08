"""Gera a voz de um personagem no Gemini (API Interactions), um pedido só.

Uso: python pipeline/gerar_voz.py <falas.json> <ficha> <modelo> <saida.wav> [--sons ARA_1B,ARA_2]
  ficha: chave em dublagem/fichas.json (ex.: aradesh)
  modelo: gemini-3.8-flash-tts | gemini-3.8-flash-lite-tts | gemini-3.1-flash-tts-preview (generateContent)
  --sons: gera só essas falas (refazimento)
Chave: GEMINI_API_KEY ou ~/.config/gemini/api-1.key (nunca impressa).
Python: qualquer um (só biblioteca padrão).
"""
import argparse
import base64
import json
import os
import struct
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DUB = Path(__file__).resolve().parent.parent / 'dublagem'


def montar_corpo(falas, fx, f, modelo):
    base = (f"{f['idadeAparente']}, {f['sexo']}; tom {f['tom']}; timbre {f['timbre']}; ritmo {f['ritmo']}. "
            f"{fx['ritmoGlobal']}. Pronúncia: {fx['pronuncia']}. Fala em português do Brasil.")
    parts = [{'type': 'text', 'text': x['texto'] + ('\n' if i < len(falas) - 1 else ''),
              'annotations': [{'type': 'speech_metadata', 'speaker': f['nome'],
                               'style': base + ' Nesta fala: ' + x['estilo'] + '. Faça uma pausa clara de um segundo depois desta fala.'}]}
             for i, x in enumerate(falas)]
    return {'model': modelo, 'input': [{'type': 'user_input', 'content': parts}], 'response_format': {'type': 'audio'},
            'generation_config': {'temperature': 0.3, 'speech_config': [{'voice': f['voiceName']}]}}


def montar_corpo_31(falas, fx, f):
    """O 3.1 não aceita speech_metadata: a direção vai no texto, e só o que difere do padrão entre colchetes."""
    cab = (f"Leia o roteiro em português do Brasil, com uma única voz do início ao fim. Personagem: {f['nome']}, "
           f"{f['idadeAparente']}, {f['sexo']}; tom {f['tom']}; timbre {f['timbre']}; ritmo {f['ritmo']}. "
           f"Pronúncia: {fx['pronuncia']}. Faça uma pausa clara de um segundo entre as falas. Não leia o que está entre colchetes.")
    linhas = []
    for x in falas:
        est = x['estilo'].replace('conforme o sentido e a emoção da fala', '').replace('; incluir de forma audível: ', '').strip(' ;')
        linhas.append((f'[{est}] ' if est else '') + x['texto'])
    return {'contents': [{'parts': [{'text': cab + '\n\n' + '\n\n'.join(linhas)}]}],
            'generationConfig': {'responseModalities': ['AUDIO'],
                                 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': f['voiceName']}}}}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('falas'); ap.add_argument('ficha'); ap.add_argument('modelo'); ap.add_argument('saida')
    ap.add_argument('--sons')
    a = ap.parse_args()
    fx = json.load(open(DUB / 'fichas.json', encoding='utf8')); f = fx['personagens'][a.ficha]
    falas = json.load(open(a.falas, encoding='utf8'))['falas']
    if a.sons:
        quero = [s.strip().upper() for s in a.sons.split(',')]
        falas = [x for x in falas if x['som'].upper() in quero]
        faltam = set(quero) - {x['som'].upper() for x in falas}
        if faltam:
            sys.exit(f'sons não achados em {a.falas}: {sorted(faltam)}')
    key = os.environ.get('GEMINI_API_KEY') or open(os.path.expanduser('~/.config/gemini/api-1.key')).read().strip()
    v31 = a.modelo.startswith('gemini-3.1')
    url = 'https://generativelanguage.googleapis.com/v1beta/' + (f'models/{a.modelo}:generateContent' if v31 else 'interactions')
    req = urllib.request.Request(url, data=json.dumps(montar_corpo_31(falas, fx, f) if v31 else montar_corpo(falas, fx, f, a.modelo)).encode(),
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': key})
    t = time.time()
    try:
        r = json.load(urllib.request.urlopen(req, timeout=900))
    except urllib.error.HTTPError as e:
        sys.exit(f'HTTP {e.code} {e.read()[:600].decode("utf8", "replace")}')
    dt = time.time() - t
    pedacos = []

    def walk(o):
        if isinstance(o, dict):
            if o.get('type') == 'audio' and isinstance(o.get('data'), str):
                pedacos.append(base64.b64decode(o['data']))
            elif isinstance(o.get('inlineData'), dict):
                pedacos.append(base64.b64decode(o['inlineData']['data']))
            else:
                [walk(v) for v in o.values()]
        elif isinstance(o, list):
            [walk(v) for v in o]
    walk(r); aud = b''.join(pedacos)
    if v31:
        fim = (r.get('candidates') or [{}])[0].get('finishReason')
        if fim != 'STOP':
            sys.exit(f'RECUSADO ou cortado: finishReason={fim} {json.dumps(r.get("promptFeedback", {}))}')
    if not aud:
        sys.exit('SEM AUDIO ' + json.dumps(r)[:1500])
    if aud[:4] != b'RIFF':
        aud = (b'RIFF' + struct.pack('<I', 36 + len(aud)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, 24000, 48000, 2, 16)
               + b'data' + struct.pack('<I', len(aud)) + aud)
    Path(a.saida).write_bytes(aud)
    print(json.dumps({'modelo': a.modelo, 'voz': f['voiceName'], 'falas': len(falas),
                      'palavras': sum(len(x['texto'].split()) for x in falas),
                      'geracao_s': round(dt, 1), 'audio_s': round((len(aud) - 44) / 48000, 1)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
