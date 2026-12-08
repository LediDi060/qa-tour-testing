import os
import time
import urllib.error
import urllib.request

url = os.environ.get("BASE_URL", "http://localhost:8080")
for attempt in range(90):
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            if response.status == 200 and b"root" in response.read():
                print(f"Service ready: {url}")
                break
    except (OSError, urllib.error.URLError):
        pass
    print(f"Waiting for {url} ({attempt+1}/90)")
    time.sleep(2)
else:
    raise SystemExit(f"Service not ready: {url}")
