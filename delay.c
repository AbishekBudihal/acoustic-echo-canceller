#include "delay.h"

enum { DELAY_SAMPLES = 320 }; // 20 ms at 16 kHz

float delay_process_sample(float input) {
    static float history[DELAY_SAMPLES] = {0.0f};
    static int idx = 0;

    float delayed = history[idx];
    history[idx] = input;
    idx = (idx + 1) % DELAY_SAMPLES;

    return delayed;
}