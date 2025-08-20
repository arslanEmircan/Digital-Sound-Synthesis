import numpy as np
import soundfile as sf
import os

sample_rate = 44100
duration = 5.0  # saniye
carrier_freq = 300.0     # taşıyıcı frekans
modulator_freq = 200.0   # modülatör frekans
mod_index = 20.0         # yüksek modülasyon yoğunluğu seçildi çünkü sesin daha yoğun ve zengin gözükmesi gerekir

t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

# zarf fonksiyonu (çan etkisi – kısa atak + uzun sönümleme)
def bell_envelope(t):
    attack_time = 0.02
    envelope = np.ones_like(t)
    attack = int(attack_time * sample_rate)
    envelope[:attack] = np.linspace(0, 1, attack)
    envelope *= np.exp(-2 * t)  # üstsel sönümleme
    return envelope

envelope = bell_envelope(t)

# fm sentezi
signal = np.sin(2 * np.pi * carrier_freq * t + mod_index * np.sin(2 * np.pi * modulator_freq * t))
signal *= envelope
signal /= np.max(np.abs(signal))  # normalize et

# Kayıt klasörü
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# Dosya kaydet
output_path = os.path.join(output_dir, "fm_effect.wav")
sf.write(output_path, signal, sample_rate)

print(f"✅ FM efekt üretildi: {output_path}")

