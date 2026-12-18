# Acoustic Echo Canceller

NLMS acoustic echo canceller in Python with a standalone C circular delay buffer (`delay.c` / `delay.h`).

## Signal Flow
`far_end` → `[delay buffer]` → `[512-tap NLMS]` → `echo_hat` → `mic - echo_hat` → `cleaned`

## Results

| Synthetic (16 kHz, μ=0.25) — **24.87 dB ERLE** | Real Room (Jabra PanaCast 50) — **0.79 dB ERLE** |
| :---: | :---: |
| ![Synthetic AEC](plots/synthetic_aec.png) | ![Real-Room AEC](plots/real_room_aec.png) |

*Real-room drop is expected: uncompensated USB/OS latency (>32 ms) and no double-talk detector.*

## Run
```bash
# Offline benchmark + plots
pip install numpy matplotlib
python offline_aec_test.py
python make_plots.py

# Live audio test
python live_test.py

# C delay buffer demo
gcc main.c delay.c -o aec_demo -lm && ./aec_demo
