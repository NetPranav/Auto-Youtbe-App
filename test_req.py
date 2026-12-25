import os
from pathlib import Path

_env = Path(__file__).with_name('.env')
for _line in _env.read_text(encoding='utf-8').splitlines() if _env.exists() else []:
    if _line.startswith('NVIDIA_NIM_API_KEY='):
        os.environ.setdefault('NVIDIA_NIM_API_KEY', _line.split('=', 1)[1].strip())
import requests

headers = {
    "Authorization": f"Bearer {os.environ.get('NVIDIA_NIM_API_KEY', '')}",
    "Content-Type": "application/json"
}

resp = requests.get("https://integrate.api.nvidia.com/v1/models", headers=headers)
if resp.status_code == 200:
    models = [m['id'] for m in resp.json()['data']]
    images = [m for m in models if 'stability' in m.lower() or 'sdxl' in m.lower() or 'diffusion' in m.lower()]
    print(f"Image models: {images}")
else:
    print(f"Response: {resp.text}")
