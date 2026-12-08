"""Sound effects, synthesized here (no samples, no licences): card flick, chip clink, chip pile, record scratch,
cash register, thud, bubble pop, boing. events(tl) reads the timeline and places a sound on every card deal,
flip, chip move, rake, stamp and reaction; mix() lays them quietly under the voice."""
import numpy as np
import soundfile as sf

SR = 48000
RNG = np.random.default_rng(7)


def _t(d): return np.arange(int(d * SR)) / SR


def _env(n, attack=0.002, decay=0.08):
    t = np.arange(n) / SR
    return np.minimum(t / attack, 1.0) * np.exp(-t / decay)


def flick():
    n = int(0.07 * SR); x = RNG.standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))                 # brighter noise
    return 0.5 * x * _env(n, 0.001, 0.018)


def clink(f0=2600):
    t = _t(0.35); y = np.zeros_like(t)
    for k, f in enumerate((f0, f0 * 1.52, f0 * 2.03)):
        y += np.sin(2 * np.pi * f * t) * np.exp(-t / (0.09 - k * 0.02)) / (k + 1)
    y2 = np.zeros(int(0.045 * SR) + len(y)); y2[:len(y)] += y; y2[int(0.045 * SR):] += 0.6 * y
    return 0.35 * y2


def chips():
    out = np.zeros(int(0.6 * SR))
    for k in range(6):
        c = clink(2300 + RNG.uniform(-300, 500)) * RNG.uniform(0.4, 0.8)
        s = int(RNG.uniform(0, 0.4) * SR); out[s:s + len(c)] += c[:len(out) - s]
    return out


def scratch():
    t = _t(0.5)
    f = np.where(t < 0.22, 700 - 2200 * t, 220 + 1800 * (t - 0.22))
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
    noise = RNG.standard_normal(len(t)) * 0.25
    return 0.42 * (saw + noise) * np.minimum(t / 0.01, 1) * np.exp(-((t - 0.25) / 0.22) ** 2)


def kaching():
    t = _t(1.0)
    click = np.zeros_like(t); n = int(0.05 * SR)
    click[:n] = RNG.standard_normal(n) * _env(n, 0.001, 0.01) * 0.6
    bell = np.zeros_like(t); s = int(0.08 * SR); tb = t[:len(t) - s]
    for f, a in ((1880, 1.0), (2820, 0.6), (4100, 0.35), (5640, 0.2)):
        bell[s:] += a * np.sin(2 * np.pi * f * tb) * np.exp(-tb / 0.35)
    return 0.35 * bell + click


def thud():
    t = _t(0.22); f = 140 - 300 * t
    return 0.7 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.06)


def pop():
    t = _t(0.09); f = 420 + 7000 * t
    return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.09)


def boing():
    t = _t(0.6); f = 230 + 90 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.3) + 120 * t
    return 0.45 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.25) * np.minimum(t / 0.01, 1)


SOUNDS = {'flick': flick, 'clink': clink, 'chips': chips, 'scratch': scratch, 'kaching': kaching,
          'thud': thud, 'pop': pop, 'boing': boing}


def events(tl):
    """(time, kind, gain) for every sound the timeline implies"""
    ev = []
    scenes = tl.scenes
    for si, sc in enumerate(scenes):
        end = scenes[si + 1]['start'] if si + 1 < len(scenes) else tl.dur
        def add(t, kind, g=1.0):
            if t is not None and t > -50 and sc['start'] - 0.05 <= t < end: ev.append((t, kind, g))
        for e in sc['els']:
            ty = e['type']
            if ty == 'poker_table':
                for i, st in enumerate(e['seats']):
                    d = e.get(f'_d{i}_at', -100)
                    for j in range(len(st.get('cards', []))): add(d + j * 0.14, 'flick', 0.8)
                    add(e.get(f'_f{i}_at'), 'flick'); add(e.get(f'_o{i}_at'), 'flick', 0.7); add(e.get(f'_k{i}_at'), 'flick')
                    w = e.get(f'_w{i}_at');  add(None if w is None else w + 0.3, 'chips')
                    for n, r in enumerate(st.get('reacts', [])):
                        add(e.get(f'_r{i}_{n}_at'), 'boing' if r['kind'] == 'shock' else 'pop', 0.9)
                for k in range(len(e.get('board', []))):
                    add(e.get(f'_b{k}_at'), 'flick', 0.8); add(e.get(f'_x{k}_at'), 'thud', 0.8)
                add(e.get('_pot_at'), 'clink', 0.8)
                r = e.get('_rake_at'); add(None if r is None else r + 0.75, 'kaching')
                for n, r in enumerate(e.get('dealer_reacts', [])): add(e.get(f'_dr{n}_at'), 'pop', 0.9)
            elif ty == 'card_rows':
                for i, row in enumerate(e['rows']):
                    for j in range(len(row['cards'])):
                        add(e.get(f'_c{i}_{j}_at'), 'flick', 0.8); add(e.get(f'_x{i}_{j}_at'), 'thud', 0.8)
            elif ty == 'stamp':
                add(e.get('_t0'), 'thud')
            elif ty == 'sfx':
                add(e.get('_t0'), e['kind'], e.get('gain', 1.0))
    return sorted(ev)


def mix(wav, ev, level=0.42):
    v, sr = sf.read(wav, dtype='float32')
    assert sr == SR, sr
    mono = v if v.ndim == 1 else v.mean(axis=1)
    fx = np.zeros(len(mono) + SR, np.float32)
    for t, kind, g in ev:
        s = int(t * SR); y = SOUNDS[kind]().astype(np.float32) * g
        if 0 <= s < len(fx): fx[s:s + len(y)] += y[:len(fx) - s]
    out = mono + level * fx[:len(mono)]
    peak = np.abs(out).max()
    if peak > 0.98: out = out / peak * 0.98
    sf.write(wav, out, SR, subtype='PCM_16')
    return len(ev)
