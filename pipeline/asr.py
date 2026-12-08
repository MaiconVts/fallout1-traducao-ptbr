"""Transcreve com faster-whisper medium e grava [[palavra, ini, fim], ...].

Uso (Python com faster-whisper, HF_HUB_OFFLINE=1):
  python pipeline/asr.py <audio.wav> <saida.asr.json> [threads]
"""
import json
import sys
import time

from faster_whisper import WhisperModel

wav, out = sys.argv[1], sys.argv[2]
th = int(sys.argv[3]) if len(sys.argv) > 3 else 4
m = WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=th)
t = time.time()
segs, _ = m.transcribe(wav, language='pt', word_timestamps=True, vad_filter=False, beam_size=5,
                       condition_on_previous_text=False)
W = [[w.word, round(w.start, 2), round(w.end, 2)] for s in segs for w in s.words]
json.dump(W, open(out, 'w', encoding='utf8'), ensure_ascii=False)
print(out, len(W), 'palavras', round(time.time() - t), 's')
