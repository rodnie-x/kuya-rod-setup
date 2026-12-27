"""Local 48 kHz mix. Supply three aligned, full-length PCM16 WAV stems."""
import sys
from pathlib import Path
import numpy as np
from scipy.io.wavfile import read, write
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
from scipy.signal import butter, sosfilt

RATE = 48000


def load(path):
    rate, data = read(path)
    if rate != RATE or data.dtype != np.int16:
        raise ValueError("Expected 48 kHz PCM16 WAV")
    stereo = data[:, None] if data.ndim == 1 else data
    if stereo.shape[1] > 2:
        raise ValueError("Use mono or stereo stems")
    return stereo.astype('f') / 32768


def mix(voice, music, effects):
    n = len(voice)
    if not n or len(music) != n or len(effects) != n:
        raise ValueError("Pad or trim stems to the same nonzero length")
    def level(signal):
        samples = np.mean(signal**2, axis=1)
        blocks = np.pad(samples, (0, -n % 480)).reshape(-1, 480)
        return 10*np.log10(1e-10 + blocks.mean(axis=1))
    def envelope(db):
        values = np.interp(np.arange(n)/480, np.arange(len(db)), db)
        return (10**(values/20)).astype('f')[:, None]
    def filt(x, hz, kind):
        return sosfilt(butter(2, hz, kind, fs=RATE, output='sos'), x, axis=0)
    speech = gaussian_filter1d(maximum_filter1d(np.clip((level(voice)+43)/18, 0, 1), 25), 7)
    bed = filt(music, 75, 'highpass')
    bed = .55*bed + .45*filt(bed, 1150, 'lowpass')
    loud = gaussian_filter1d(maximum_filter1d(level(bed), 120), 62)
    ref = 10*np.log10(1e-10 + np.mean(voice**2))
    target = np.clip(ref-17, -43, -32)
    gain = gaussian_filter1d(np.clip(target-loud+4.8-5*speech, -50, 18), 24)
    bed *= envelope(gain)
    tail = min(n, RATE)
    bed[-tail:] *= np.linspace(1, 0, tail)[:, None]
    fx_gain = np.minimum(0, target-maximum_filter1d(level(effects), 40))
    out = voice + bed + effects*envelope(fx_gain-2*speech)
    out *= .86/max(1, np.max(np.abs(out)))
    return np.broadcast_to(out, (n, 2))


if __name__ == '__main__':
    v, m, fx, dest = sys.argv[1:]
    output = mix(load(v), load(m), load(fx))
    with Path(dest).open('xb') as f:
        write(f, RATE, np.int16(output*32767))
