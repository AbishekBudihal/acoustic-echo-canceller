#define MINIAUDIO_IMPLEMENTATION
#include "miniaudio.h"
#include "delay.h"
#include <stdio.h>

void data_callback(ma_device* pDevice, void* pOutput, const void* pInput, ma_uint32 frameCount) {
    const float* in = (const float*)pInput;
    float* out      = (float*)pOutput;

    (void)pDevice;
    if (in == NULL || out == NULL) {
        return;
    }

    for (ma_uint32 i = 0; i < frameCount; i++) {
        out[i] = delay_process_sample(in[i]);
    }
}

int main(void) {
ma_device_config config = ma_device_config_init(ma_device_type_duplex);
config.capture.format    = ma_format_f32;
config.capture.channels  = 1;
config.playback.format   = ma_format_f32;
config.playback.channels = 1;
config.sampleRate        = 16000;
config.dataCallback      = data_callback;

ma_device device;
if (ma_device_init(NULL, &config, &device) != MA_SUCCESS) {
    printf("Failed to initialize duplex audio device.\n");
    return -1;
}

if (ma_device_start(&device) != MA_SUCCESS) {
    printf("Failed to start duplex audio device.\n");
    ma_device_uninit(&device);
    return -1;
}

printf("Running duplex audio test on Jabra PanaCast. Press Enter to stop...\n");
getchar();

ma_device_uninit(&device);
return 0;
}
