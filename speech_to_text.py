import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import time

# =========================
# CONFIG
# =========================

SAMPLE_RATE = 16000

print("Import successful")

print("Loading Whisper model...")

try:
    model = WhisperModel(
        "tiny",            # start with tiny
        device="cpu",
        compute_type="int8"
    )

    print("Model loaded successfully!")

except Exception as e:
    print("Model loading failed:")
    print(e)
    exit()

# =========================
# RECORD AUDIO
# =========================

def record_until_enter():

    recording = []

    def callback(indata, frames, time_info, status):
        if status:
            print(status)

        recording.append(indata.copy())

    print("\nStart speaking...")
    print("Press ENTER when finished.\n")

    stream = sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype=np.int16,
        callback=callback
    )

    stream.start()

    input()

    stream.stop()
    stream.close()

    if len(recording) == 0:
        return None

    return np.concatenate(recording, axis=0)


# =========================
# TRANSCRIBE
# =========================

def transcribe(audio):

    audio = audio.flatten().astype(np.float32)
    audio /= 32768.0

    start = time.time()

    segments, info = model.transcribe(
        audio,
        language="en",
        beam_size=1
    )

    transcript = []

    for segment in segments:
        transcript.append(segment.text)

    end = time.time()

    print(f"\nTranscription Time: {end-start:.2f} sec")

    return " ".join(transcript)


# =========================
# MAIN
# =========================

while True:

    try:

        audio = record_until_enter()

        if audio is None:
            continue

        print("\nTranscribing...")

        result = transcribe(audio)

        print("\n===== TRANSCRIPT =====")
        print(result)
        print("======================")

    except KeyboardInterrupt:
        print("\nExiting...")
        break

    except Exception as e:
        print("\nERROR:")
        print(e)