import json
import urllib.request

request = urllib.request.Request(
    "http://localhost:8000/v1/meetings",
    data=b'{"title":"Architecture Review","transcript":"Alice: We decided to use PostgreSQL. Bob: I will prepare the migration plan by Friday. Alice: Action item: review security controls."}',
    headers={"content-type": "application/json", "x-api-key": "local-development-key"},
    method="POST",
)
with urllib.request.urlopen(request, timeout=10) as response:
    body = json.load(response)
assert "meeting_id" in body, body
print(json.dumps(body, indent=2))
