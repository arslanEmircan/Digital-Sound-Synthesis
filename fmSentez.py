import numpy as np
import soundfile as sf
import os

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

sample_rate = 44100
modulator_freq = 220.0  # sabit modülatör
mod_index = 5.0         # modülasyon indeksi - yoğunluğu : arttıkça yan bantlar artar ve ses zenginleşir
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)


notes = [
    "E5", "E5", "E5", "E5",
    "F#5", "A5", "G5", "F#5",
    "C6", "B5", "A#5", "A5",
    "G5", "F#5", "E5", "D5"
] * 2

durations = [0.3] * len(notes)

def apply_envelope(signal, sr, duration):
    t = np.linspace(0, duration, int(sr * duration), endpoint=False)
    envelope = np.ones_like(t)
    attack = int(0.03 * sr)
    envelope[:attack] = np.linspace(0, 1, attack)
    envelope *= np.exp(-3 * t)
    return signal * envelope

# melodinin üretimi
full_signal = np.array([], dtype=np.float32)

for note, dur in zip(notes, durations):
    carrier_freq = note_freqs[note]
    t = np.linspace(0, dur, int(sample_rate * dur), endpoint=False)

    # fm sentezinin formüşü
    signal = np.sin(2 * np.pi * carrier_freq * t + mod_index * np.sin(2 * np.pi * modulator_freq * t))

    # zarfın uygulanması ve normalize
    signal = apply_envelope(signal, sample_rate, dur)
    signal /= np.max(np.abs(signal))
    full_signal = np.concatenate((full_signal, signal))

# sinyalin normalize edilmesi
full_signal /= np.max(np.abs(full_signal))

# dosyanın kaydedilmesi
output_path = os.path.join(output_dir, "lastofus_tab_fm.wav")
sf.write(output_path, full_signal, sample_rate)

print(f"Ses dosyası oluşturuldu")
