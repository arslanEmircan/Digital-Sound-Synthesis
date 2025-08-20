import numpy as np
import soundfile as sf
import os

# nota ve frekanslar
note_freqs = {
    "D5": 587.33,
    "E5": 659.25,
    "F#5": 739.99,
    "G5": 783.99,
    "A5": 880.00,
    "A#5": 932.33,
    "B5": 987.77,
    "C6": 1046.50,
}

# ses parametreleri
sample_rate = 44100
harmonics = 10
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

notes = [
    "E5", "E5", "E5", "E5",
    "F#5", "A5", "G5", "F#5",
    "C6", "B5", "A#5", "A5",
    "G5", "F#5", "E5", "D5"
] * 2

durations = [0.3] * len(notes)

# Envelope fonksiyonu (attack + exponential decay)
def apply_envelope(signal, sr, duration):
    t = np.linspace(0, duration, int(sr * duration), endpoint=False)
    envelope = np.ones_like(t)
    attack = int(0.03 * sr)
    envelope[:attack] = np.linspace(0, 1, attack)
    envelope *= np.exp(-3 * t)
    return signal * envelope

# melodiyi oluşturma
full_signal = np.array([], dtype=np.float32)

for note, dur in zip(notes, durations):
    freq = note_freqs[note]
    t = np.linspace(0, dur, int(sample_rate * dur), endpoint=False)
    signal = np.zeros_like(t)

    # Additif sentez
    for n in range(1, harmonics + 1):
        amplitude = 1.0 / n
        signal += amplitude * np.sin(2 * np.pi * freq * n * t)

    # zarfın uygulanması
    signal = apply_envelope(signal, sample_rate, dur)
    signal /= np.max(np.abs(signal))  # normalize edilmesi
    full_signal = np.concatenate((full_signal, signal))

# tüm sinyalin normalize et
full_signal /= np.max(np.abs(full_signal))

# Kaydet
output_path = os.path.join(output_dir, "lastofus_tab_additive.wav")
sf.write(output_path, full_signal, sample_rate)

print(f"Ses dosyası oluşturuldu")
