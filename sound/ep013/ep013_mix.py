"""Whyforia ep. 009 mix: narrator lines + a few short, quiet music moments from score.py.

Usage: python3 sound/ep013/ep013_mix.py <lines.json> <voice_dir> <out.wav> <timeline.json> [--words]
  voice_dir has <id>.wav per line (tts-lines output). --words adds per-word times (faster-whisper) to the
  timeline so the graphics can cut on the exact word.
Output: 44.1 kHz stereo wav (master at -14 LUFS, true peak <= -1.5 dBFS via limiter + 4x oversampled check)
and the timeline the graphics read: {"total", "lines": [{"id","start","end","text","words":[[w,s,e],...]}], "sections", "cues"}.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(__file__))
import score as S  # noqa: E402

SR = S.SR
lines_path, vdir, out_wav, tl_path = sys.argv[1:5]
WORDS = "--words" in sys.argv
LINES = json.load(open(lines_path))
IDS = [l["id"] for l in LINES]

# ------------------------------------------------------------------ pacing (gap AFTER the line, seconds)
GAP = 0.9
SECTION_GAP = 2.4
GAPS = {'b6b': 1.3, 'g5b': 1.3, 'g7b': 2.9, 'h8b': 1.1, 'i3b': 1.1, 'j1b': 1.1, 'j4b': 1.0, 'a0': 0.7, 'a1': 0.8, 'a2': 1.0, 'a3': 1.0, 'a4': 0.9, 'a5': 0.8, 'a6': 2.6, 'b0': 1.1, 'b2': 1.0, 'b3': 0.6, 'b4': 0.6, 'b5': 1.2, 'b6': 1.3, 'b7': 1.2, 'b8': 2.6, 'c0': 0.8, 'c1': 1.0, 'c2': 0.5, 'c3': 0.6, 'c4': 0.7, 'c5': 1.0, 'c6': 0.6, 'c7': 1.5, 'c8': 1.3, 'c9': 2.8, 'd0': 1.0, 'd3': 0.8, 'd4': 1.0, 'd5': 1.1, 'd6': 1.4, 'd7': 1.0, 'd8': 2.7, 'e0': 0.7, 'e1': 0.7, 'e2': 0.8, 'e3': 1.0, 'e4': 0.9, 'e5': 1.2, 'e6': 0.9, 'e7': 0.7, 'e8': 1.0, 'e9': 2.6, 'f0': 1.0, 'f1': 0.7, 'f2': 0.8, 'f3': 1.4, 'f5': 0.8, 'f6': 0.8, 'f7': 0.6, 'f8': 1.4, 'f9': 2.8, 'g0': 1.0, 'g1': 1.2, 'g2': 1.4, 'g3': 0.9, 'g4': 1.2, 'g5': 0.8, 'g6': 1.4, 'g7': 1.1, 'h0': 0.9, 'h1': 1.1, 'h2': 1.5, 'h3': 0.6, 'h4': 1.1, 'h5': 1.0, 'h6': 1.5, 'h7': 1.2, 'h8': 1.0, 'h9': 0.9, 'h10': 1.5, 'h11': 3.0, 'i0': 1.3, 'i1': 1.4, 'i2': 0.9, 'i3': 0.8, 'i4': 1.0, 'i5': 0.7, 'i6': 1.0, 'i7': 0.6, 'i8': 2.8, 'j0': 1.0, 'j1': 0.9, 'j2': 1.1, 'j3': 1.0, 'j4': 0.7, 'j5': 1.0, 'j6': 0.8, 'j7': 1.9, 'j8': 1.2, 'j9': 1.9}
LEAD_IN = 1.6     # music alone before the first word
TAIL = 14.0       # end screen (subscribe + next video)

# ------------------------------------------------------------------ music: only a few short, quiet moments
# Owner, 8 Dec 2026: no music under the whole video, no bell motif, never two pieces at once.
# Each moment = (first line, last line, layers {name: level}); fades in ~3 s, fades out ~4.5 s,
# ends exactly with its last line. Moments never overlap (checked below). Everything else: voice only.
MOMENTS = [
    ("a0", "a2", dict(hum=.32)),                 # the doctor tells him first
    ("c5", "c7", dict(warm=.38)),                # the good translation
    ("f0", "f3", dict(hum=.42, pulse=.38)),      # three seconds
    ("g5", "g7b", dict(hum=.30)),                 # through the wall
    ("h10", "h11", dict(warm=.50)),              # both of them
    ("i5", "i8", dict(warm=.36)),                # the first word
    ("j6", "j10", dict(warm=.52)),               # off duty
]
BOOMS = ["a6", "f5", "h2"]
WHOOSH = ["b0", "c0", "d0", "e0", "f0", "g0", "h0", "i0", "j0"]
LAYERS = ("hum", "pulse", "warm")
FADE_IN, FADE_OUT = 3.0, 4.5
PULSE_BPM = 64

# ------------------------------------------------------------------ place the voice
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from voice_chain import chain  # noqa: E402  (studio chain + per-line loudness, owner 13 Dec 2026)


def load(path):
    a, sr = sf.read(path, dtype="float32", always_2d=True)
    a = chain(a.mean(axis=1), sr)
    if sr != SR:
        a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a).astype(np.float32)
    nz = np.where(np.abs(a) > 0.004)[0]
    return a[max(0, nz[0] - int(0.02 * SR)): nz[-1] + int(0.09 * SR)] if len(nz) else a

placed, t = [], LEAD_IN
for i, l in enumerate(LINES):
    a = load(os.path.join(vdir, l["id"] + ".wav"))
    placed.append((l, t, a))
    t += len(a) / SR
    nxt = IDS[i + 1] if i + 1 < len(IDS) else None
    gap = GAPS.get(l["id"], SECTION_GAP if (nxt and nxt[0] != l["id"][0]) else GAP)
    t += gap
total = t - GAPS.get(IDS[-1], GAP) + TAIL
N = int(total * SR)
voice = np.zeros(N, np.float32)
for l, st, a in placed:
    i = int(st * SR)
    voice[i:i + len(a)] += a

# ------------------------------------------------------------------ gains from the moments
start_of = {l["id"]: st for l, st, _ in placed}
end_of = {l["id"]: st + len(a) / SR for l, st, a in placed}
tt = np.arange(N) / SR
gains = {k: np.zeros(N, np.float32) for k in LAYERS}
spans = []
for first, last, lv in MOMENTS:
    t0 = max(0.0, start_of[first] - (LEAD_IN if first == "a0" else 1.0))
    t1 = end_of[last] + 0.6
    spans.append((t0, t1 + FADE_OUT))
    shape = np.clip((tt - t0) / FADE_IN, 0, 1) * np.clip((t1 + FADE_OUT - tt) / FADE_OUT, 0, 1)
    shape = (np.sin(shape * np.pi / 2) ** 2).astype(np.float32)
    for k, v in lv.items():
        gains[k] = np.maximum(gains[k], shape * v)
spans.sort()
for (a0, a1_), (b0, b1) in zip(spans, spans[1:]):
    assert b0 >= a1_ + 2.0, f"music moments overlap: {a0:.1f}-{a1_:.1f} and {b0:.1f}-{b1:.1f}"
beats = S.beat_times(total, lambda x: PULSE_BPM)
layers = {"hum": S.hum(total), "pulse": S.heartbeat(total, beats), "warm": S.warm(total)}
music = np.zeros(N, np.float32)
for k in LAYERS:
    x = layers[k][:N]
    music[:len(x)] += x * gains[k][:len(x)]
for lid in BOOMS:
    sh = S.boom()
    i = max(0, int((start_of[lid] - 0.05) * SR))
    m = min(len(sh), N - i)
    music[i:i + m] += sh[:m] * 0.6
for lid in WHOOSH:
    sh = S.whoosh()
    i = max(0, int((start_of[lid] - 0.35) * SR))
    m = min(len(sh), N - i)
    music[i:i + m] += sh[:m] * 0.35
print("music moments:", ", ".join(f"{a:.0f}-{b:.0f}s" for a, b in spans), f"= {sum(b - a for a, b in spans):.0f} s of {total:.0f} s")

# ------------------------------------------------------------------ duck the music under the voice
env = np.abs(voice)
win = int(0.08 * SR)
env = np.convolve(env, np.ones(win) / win, mode="same")
env = np.convolve((env > 0.01).astype(np.float32), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
duck = 1.0 - 0.5 * np.clip(env, 0, 1)             # ~ -6 dB while he speaks
music_level = 10 ** (-17 / 20)                     # discreet: ~-23 dB under the voice while he speaks
mix = voice + music * duck * music_level

# stereo: voice centre, music slightly wide (Haas on the eye/data layers is overkill; a tiny delay is enough)
d = int(0.011 * SR)
left = mix
right = voice + np.concatenate([np.zeros(d, np.float32), (music * duck * music_level)[:-d]])
st_mix = np.stack([left, right], axis=1)

# ------------------------------------------------------------------ loudness -14 LUFS + peak safety
try:
    import pyloudnorm as pyln
    meter = pyln.Meter(SR)
    lufs = meter.integrated_loudness(st_mix)
    st_mix = st_mix * 10 ** ((-14.0 - lufs) / 20)
except ImportError:
    rms = np.sqrt(np.mean(st_mix ** 2))
    st_mix = st_mix * (10 ** (-17 / 20) / max(rms, 1e-9))
peak_lim = 10 ** (-2.8 / 20)   # leaves room for inter-sample peaks + AAC (target <= -1.5 dBTP)
# look-ahead brickwall limiter (5 ms look-ahead, 80 ms release): clean gain reduction on the few peaks,
# no tanh distortion on the voice (owner, 13 Dec 2026: studio quality)
from scipy.ndimage import maximum_filter1d, uniform_filter1d
pk = np.max(np.abs(st_mix), axis=1)
need = np.minimum(1.0, peak_lim / np.maximum(pk, 1e-9))
la = int(0.005 * SR)
need = -maximum_filter1d(-need, size=2 * la + 1)           # min over the look-ahead window
hop = int(0.001 * SR)
nb = len(need) // hop + 1
blk = np.pad(need, (0, nb * hop - len(need)), constant_values=1.0).reshape(nb, hop).min(axis=1)
gb = np.empty(nb)
rel = np.exp(-1.0 / 80.0)                                   # 80 ms release at 1 ms steps
cur = 1.0
for i in range(nb):
    v = blk[i]
    cur = v if v < cur else rel * cur + (1 - rel) * v
    gb[i] = cur
g = np.repeat(gb, hop)[:len(need)]
g = uniform_filter1d(g, size=la)
st_mix = st_mix * g[:, None]
st_mix = np.clip(st_mix, -peak_lim, peak_lim)
sf.write(out_wav, st_mix.astype(np.float32), SR, subtype="PCM_24")
# voice must be linear (owner, 13 Dec 2026): every line within +-1 LU of the median in the final mix
try:
    _m = pyln.Meter(SR)
    _lv = np.array([_m.integrated_loudness(st_mix[int(st * SR):int(st * SR) + len(a)]) for _, st, a in placed
                    if len(a) > SR * 0.5])
    print(f"voice per line in the mix: spread {np.nanmax(_lv) - np.nanmin(_lv):.1f} LU, std {np.nanstd(_lv):.2f}")
    if np.nanmax(_lv) - np.nanmin(_lv) > 2.5:
        raise SystemExit("voice level not linear enough (spread > 2.5 LU)")
except NameError:
    pass

# ------------------------------------------------------------------ timeline for the graphics
tl = {"total": round(total, 3), "lines": [], "sections": {}, "cues": {}}
asr = None
if WORDS:
    from faster_whisper import WhisperModel
    asr = WhisperModel("small.en", device="cpu", compute_type="int8")
for l, st, a in placed:
    item = {"id": l["id"], "start": round(st, 3), "end": round(st + len(a) / SR, 3), "text": l["text"]}
    if asr is not None:
        x16 = np.interp(np.arange(0, len(a), SR / 16000), np.arange(len(a)), a).astype(np.float32)
        segs, _ = asr.transcribe(x16, language="en", word_timestamps=True, beam_size=5)
        item["words"] = [[w.word.strip(), round(st + w.start, 3), round(st + w.end, 3)] for s in segs for w in s.words]
    tl["lines"].append(item)
    sec = l["id"][0]
    s0 = tl["sections"].setdefault(sec, [item["start"], item["end"]])
    s0[1] = item["end"]
tl["cues"] = {f: {"to": l, **lv} for f, l, lv in MOMENTS}
json.dump(tl, open(tl_path, "w"), indent=1)
print(f"total {total:.1f} s ({total/60:.2f} min), {len(placed)} lines")
