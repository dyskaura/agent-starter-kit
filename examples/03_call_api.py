import json
from urllib.request import Request, urlopen

payload = json.dumps({"message": "请计算 (12 + 8) * 3", "session_id": "example"}).encode()
request = Request(
    "http://127.0.0.1:8000/api/v1/agent/run",
    data=payload,
    headers={"Content-Type": "application/json"},
)

with urlopen(request) as response:
    print(response.read().decode())
