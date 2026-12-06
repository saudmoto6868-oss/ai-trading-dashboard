/**
 * AudioWorkletProcessor: Converts mic input to 16kHz 16-bit linear PCM
 * and sends chunks to the main thread for Gemini Live streaming.
 */
class PCMProcessor extends AudioWorkletProcessor {
  constructor() {
    super();
    // 2048 samples at 16kHz = ~128ms of audio
    this.bufferSize = 2048;
    this.buffer = new Int16Array(this.bufferSize);
    this.bufferIndex = 0;
  }

  process(inputs) {
    const input = inputs[0];
    if (!input || !input[0]) return true;

    const channelData = input[0];
    const len = channelData.length;

    for (let i = 0; i < len; i++) {
      // Clamp between -1.0 and 1.0
      let sample = Math.max(-1, Math.min(1, channelData[i]));

      // Convert Float32 to 16-bit signed PCM integer
      this.buffer[this.bufferIndex++] = sample < 0 ? sample * 0x8000 : sample * 0x7FFF;

      if (this.bufferIndex >= this.bufferSize) {
        // Send a copy of the buffer to the main thread
        this.port.postMessage(this.buffer.slice(0, this.bufferSize));
        this.bufferIndex = 0;
      }
    }

    return true;
  }
}

registerProcessor('pcm-processor', PCMProcessor);
