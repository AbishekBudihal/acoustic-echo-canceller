import wave
import numpy as np

SR = 16000
DURATION_SEC = 6
NLMS_TAPS = 512      # 32 ms filter length
MU = 0.25
EPS = 1e-6

def save_wav(filename, data_f32, sr=SR):
    pcm16 = np.clip(data_f32 * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())

t = np.arange(SR * DURATION_SEC, dtype=np.float32) / SR

# 1. Synthetic far-end signal (pulsed multi-tone burst, 0–6s)
env = ((t % 0.8) < 0.45).astype(np.float32) * 0.4
far_end = env * (
    0.55 * np.sin(2 * np.pi * 280 * t) +
    0.30 * np.sin(2 * np.pi * 620 * t) +
    0.15 * np.sin(2 * np.pi * 1150 * t)
)

# 2. Fake room impulse response (direct path + 2 wall reflections)
rir = np.zeros(256, dtype=np.float32)
rir[40] = 0.65    # 2.5 ms direct path
rir[110] = 0.30   # ~6.9 ms reflection
rir[195] = 0.15   # ~12.2 ms reflection

echo = np.convolve(far_end, rir, mode="full")[:len(far_end)]

# 3. Light background mic noise
rng = np.random.default_rng(42)
mic_signal = echo + rng.normal(0, 0.005, size=len(far_end)).astype(np.float32)

# 4. Run NLMS echo canceller
weights = np.zeros(NLMS_TAPS, dtype=np.float32)
x_buf = np.zeros(NLMS_TAPS, dtype=np.float32)
cleaned = np.zeros_like(mic_signal)

for n in range(len(mic_signal)):
    x_buf = np.roll(x_buf, 1)
    x_buf[0] = far_end[n]
    y_hat = np.dot(weights, x_buf)
    err = mic_signal[n] - y_hat
    weights += (MU * err / (np.dot(x_buf, x_buf) + EPS)) * x_buf
    cleaned[n] = err

# 5. Measure ERLE on the second half (after convergence)
mid = len(mic_signal) // 2
mic_pow = np.mean(mic_signal[mid:] ** 2) + EPS
err_pow = np.mean(cleaned[mid:] ** 2) + EPS
erle_db = 10.0 * np.log10(mic_pow / err_pow)

save_wav("far_end_ref.wav", far_end)
save_wav("mic_with_echo.wav", mic_signal)
save_wav("aec_cleaned.wav", cleaned)

print(f"Generated far_end_ref.wav, mic_with_echo.wav, aec_cleaned.wav")
print(f"Steady-state ERLE: {erle_db:.2f} dB")
