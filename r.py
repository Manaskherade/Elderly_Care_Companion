import sounddevice as sd
import numpy as np
import wavio
import whisper
import torchaudio
import requests
import time
import os
import json
from gtts import gTTS
from pygame import mixer

# =====================
# 1️⃣ Record audio
# =====================
def record_audio(filename="audio.wav", duration=5, samplerate=16000):
    print("🎙 Recording... Speak now!")
    recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype=np.int16)
    sd.wait()
    wavio.write(filename, recording, samplerate, sampwidth=2)
    print(f"✅ Recording saved as {filename}")

# =====================
# 2️⃣ Transcribe audio
# =====================
def transcribe_audio(audio_file="audio.wav", model_name="small"):
    print("🧠 Transcribing...")
    model = whisper.load_model(model_name)

    waveform, sr = torchaudio.load(audio_file)
    waveform = waveform.mean(dim=0)
    if sr != 16000:
        resampler = torchaudio.transforms.Resample(orig_freq=sr, new_freq=16000)
        waveform = resampler(waveform)
    audio = waveform.numpy()

    result = model.transcribe(audio)
    text = result["text"].strip()

    print(f"🗣 Transcription: {text}")
    # Save text
    with open(audio_file + ".txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"💾 Saved transcription to {audio_file}.txt")
    return text

# =====================
# 3️⃣ Send to Qwen API
# =====================
def ask_qwen(prompt):
    try:
        payload = {
            "model": "qwen",
            "prompt": prompt
        }
        response = requests.post("http://localhost:11434/api/generate", json=payload, timeout=60)
        lines = response.text.strip().split("\n")

        # try multiple formats for different Ollama versions
        answer = ""
        for line in lines:
            try:
                data = json.loads(line)
                if "response" in data:
                    answer += data["response"]
                elif "message" in data and "content" in data["message"]:
                    answer += data["message"]["content"]
            except json.JSONDecodeError:
                continue

        if not answer.strip():
            print("⚠️ Qwen returned empty response. Raw data:")
            print(response.text)
            return None

        print(f"🤖 Qwen Answer: {answer.strip()}")
        return answer.strip()

    except Exception as e:
        print("⚠️ Error contacting Qwen:", e)
        return None

# =====================
# 4️⃣ Text-to-Speech
# =====================
def speak_text(text):
    try:
        # save as mp3
        tts = gTTS(text=text, lang='en')
        tts.save("response.mp3")

        # play audio using pygame
        mixer.init()
        mixer.music.load("response.mp3")
        mixer.music.play()
        while mixer.music.get_busy():
            pass
        mixer.quit()
        print("🔊 Played the response audio successfully.")

    except Exception as e:
        print("⚠️ Error in TTS:", e)

# =====================
# 5️⃣ Main Flow
# =====================
if __name__ == "__main__":
    record_audio()                      # Step 1: Record audio
    time.sleep(1)
    transcription = transcribe_audio()  # Step 2: Transcribe
    answer = ask_qwen(transcription)   # Step 3: Send to Qwen
    if answer:                          # Step 4: Speak Qwen answer
        speak_text(answer)
