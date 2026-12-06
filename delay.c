#include <stdio.h>

enum { DELAY_SAMPLES = 320 };

int main(void)
{
    float history[DELAY_SAMPLES] = {0};
    int position = 0;

    for (int n = 0; n <= 2 * DELAY_SAMPLES; ++n) {
        float speaker = (n == 0) ? 1.0f : 0.0f;
        float mic_echo = 0.5f * history[position];

        history[position] = speaker;
        position = (position + 1) % DELAY_SAMPLES;

        if (speaker != 0.0f || mic_echo != 0.0f) {
            printf("sample %3d   speaker %.1f   mic echo %.1f\n",
                   n, speaker, mic_echo);
        }
    }

    return 0;
}
