import os
from pathlib import Path

_env = Path(__file__).with_name('.env')
for _line in _env.read_text(encoding='utf-8').splitlines() if _env.exists() else []:
    if _line.startswith('NVIDIA_NIM_API_KEY='):
        os.environ.setdefault('NVIDIA_NIM_API_KEY', _line.split('=', 1)[1].strip())
from openai import OpenAI

api_key = os.environ.get('NVIDIA_NIM_API_KEY', '')
base_url = "https://integrate.api.nvidia.com/v1"

client = OpenAI(base_url=base_url, api_key=api_key)

try:
    print("Testing meta/llama3-8b-instruct...")
    completion = client.chat.completions.create(
        model="meta/llama3-8b-instruct",
        messages=[{"role":"user","content":"Hello"}],
        max_tokens=10
    )
    print("Response:", completion.choices[0].message.content)
except Exception as e:
    print("Error:", e)

try:
    print("\nTesting glm-5.2...")
    completion = client.chat.completions.create(
        model="glm-5.2",
        messages=[{"role":"user","content":"Hello"}],
        max_tokens=10
    )
    print("Response:", completion.choices[0].message.content)
except Exception as e:
    print("Error:", e)
