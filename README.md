# Acoustic Echo Canceller (NLMS & Real-Time C/Python Prototype)

An experimental acoustic echo cancellation (AEC) project built from scratch in **Python** and **C** to study circular delay buffers, Normalized Least Mean Squares (NLMS) adaptive filtering, and real-world meeting room audio behavior.

## Repository Structure
- `delay.c` / `delay.h` — 320-sample (20 ms) circular delay buffer in C
- `main.c` / `miniaudio.h` — Full-duplex C audio wrapper using `miniaudio`
- `live_test.py` — Live audio loopback test script
- `offline_aec_test.py` — Generates synthetic room echo and benchmarks NLMS
- `make_plots.py` — Generates before/after waveform plots and ERLE metrics
- `data/synthetic/` — Synthetic far-end, echo, and cleaned `.wav` files
- `data/real_room/` — Real meeting-room capture (Jabra PanaCast 50)
- `plots/` — Generated comparison plots

## Benchmark Results

### 1. Synthetic Room Echo Test
- **Setup:** 16 kHz, 512-tap NLMS filter (32 ms), step size $\mu = 0.25$, simulated direct path + 2 wall reflections + light noise.
- **Steady-state ERLE:** **24.87 dB**

![Synthetic AEC Comparison](plots/synthetic_aec.png)

### 2. Real Meeting-Room Test (Jabra PanaCast 50)
- **Setup:** 6-second capture (3 seconds quiet convergence + 3 seconds near-end speech / double-talk).
- **Overall ERLE:** **0.79 dB**

![Real-room AEC Comparison](plots/real_room_aec.png)

### Why is Real-Room ERLE lower than Synthetic?
1. **Uncompensated acoustic/USB latency:** Real OS and USB speakerphone buffering can push the true echo delay past the 32 ms (512-tap) filter window.
2. **Double-talk divergence:** Basic NLMS without a Double-Talk Detector (DTD) updates weights during near-end speech, degrading cancellation.
3. **Speakerphone DSP & room reverb:** Built-in hardware processing (AGC/noise suppression) and long reverberation tails introduce non-linearities that a short linear FIR filter cannot fully model.

## Next Steps
- Port the NLMS filter to pure C (`nlms.c` / `nlms.h`) alongside `delay.c`
- Add bulk delay estimation (cross-correlation) to align far-end reference and mic capture
- Implement a simple Geigel / energy-based Double-Talk Detector (DTD)
