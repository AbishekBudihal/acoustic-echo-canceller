import sys
import numpy as np
import sounddevice as sd

DELAY_SEC = 0.020  # 20 ms delay (matches delay.c)

devices = sd.query_devices()
hostapis = sd.query_hostapis()

def pick_devices():
    preferred_apis = [i for i, h in enumerate(hostapis) if "WASAPI" in h["name"] or "MME" in h["name"]]
    for api_idx in preferred_apis:
        j_in, j_out = None, None
        for idx, d in enumerate(devices):
            if d["hostapi"] == api_idx and ("Jabra" in d["name"] or "PanaCast" in d["name"]):
                if d["max_input_channels"] > 0 and j_in is None:
                    j_in = idx
                if d["max_output_channels"] > 0 and j_out is None:
                    j_out = idx
        if j_in is not None and j_out is not None:
            return j_in, j_out
    return sd.default.device[0], sd.default.device[1]

in_dev, out_dev = pick_devices()
native_sr = int(devices[in_dev]["default_samplerate"])
delay_samples = int(native_sr * DELAY_SEC)  # 960 samples at 48 kHz (= 20 ms)

print(f"Using Input  [{in_dev}]: {devices[in_dev]['name']} ({hostapis[devices[in_dev]['hostapi']]['name']})")
print(f"Using Output [{out_dev}]: {devices[out_dev]['name']} ({hostapis[devices[out_dev]['hostapi']]['name']})")
print(f"Native Sample Rate: {native_sr} Hz | 20 ms Delay Buffer: {delay_samples} samples")

history = np.zeros(delay_samples, dtype=np.float32)
buf_idx = 0

def audio_callback(indata, outdata, frames, time, status):
    global buf_idx
    if status:
        print(status, file=sys.stderr)
    mono_in = indata[:, 0]
    for i in range(frames):
        outdata[i, 0] = history[buf_idx]
        history[buf_idx] = mono_in[i]
        buf_idx = (buf_idx + 1) % delay_samples

print("\nRunning full-duplex 20 ms delay test on Jabra PanaCast 50. Keep volume at 20-25%.")
print("Press Enter to stop...")
with sd.Stream(device=(in_dev, out_dev), samplerate=native_sr, channels=1, dtype="float32", callback=audio_callback):
    input()
