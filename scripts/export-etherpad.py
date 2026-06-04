import os
import time
from typing import Literal
from tqdm import tqdm

import requests

PATTERN = "https://etherpad.wikimedia.org/p/%s/export/%s"

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "oeo-tools/1.0 (+https://github.com/oeo-tools; contact: you@example.com)"
})

def export_etherpad(pad_id: str, format: Literal["etherpad", "txt", "html"]) -> bytes:
    url = PATTERN % (pad_id, format)
    r = SESSION.get(url, timeout=30)
    if r.status_code == 200:
        return r.content
    raise Exception("Failed to export etherpad: %s" % r.status_code)
    
def main():
    ids = [f"oeo-dev-{i}" for i in range(120, 125)]
    os.makedirs("oeo-dev-docs", exist_ok=True)
    for pad_id in tqdm(ids):
        should_wait = False
        for format in ["etherpad", "txt", "html"]:
            # download_name = f"{pad_id}.{format.replace('txt', 'md').replace('etherpad', 'etherpad.json')}"
            download_name = f"{pad_id}.{format}"
            
            # If any file in the dir ends with the pad_id, skip it
            final_filename = next((entry.name for entry in os.scandir("oeo-dev-docs") if entry.is_file() and pad_id in entry.name and entry.name.endswith(format)), None)
            if not final_filename:
                print(f"Downloading {pad_id}")
                try:
                    data = export_etherpad(pad_id, format)
                    with open(f"oeo-dev-docs/{download_name}", "wb") as f:
                        f.write(data)
                except Exception as e:
                    print(f"Failed to export {pad_id} in {format}: {e}")
                time.sleep(1)
                should_wait = True
            else:
                print(f"Found notes from {pad_id}. Skipping download.")
            
        if should_wait:
            time.sleep(10)
        
if __name__ == "__main__":
    main()
