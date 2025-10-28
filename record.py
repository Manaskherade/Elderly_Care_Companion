import sounddevice as sd
import keyboard
from scipy.io.wavfile import write
import numpy as np

fs = 44100
print("Press 's' to stop recording...")

recorded_audio = []

def callback(indata, frames, time, status):
    recorded_audio.append(indata.copy())

with sd.InputStream(callback=callback, channels=1, samplerate=fs):
    while True:
        if keyboard.is_pressed('s'):
            print("Recording stopped.")
            break

audio_array = np.concatenate(recorded_audio, axis=0)
write("audio.wav", fs, audio_array)

