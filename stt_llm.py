# import requests
# import json

# MODEL_NAME = "qwen" 

# def ask_ollama(prompt):
#     url = "http://localhost:11434/api/generate"
#     data = {
#         "model": MODEL_NAME,
#         "prompt": prompt
#     }
#     response = requests.post(url, json=data, stream=True)
#     for line in response.iter_lines():
#         if line:
#             decoded_line = json.loads(line)
#             print(decoded_line.get("response", ""), end="", flush=True)

# with open("audio.wav.txt", "r", encoding="utf-8") as f:
#     text_input = f.read()

# ask_ollama(text_input)
