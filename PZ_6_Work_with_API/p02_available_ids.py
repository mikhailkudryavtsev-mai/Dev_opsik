import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def available_ids(base, section, phrase):
    query = urlencode({"section": section, "q": phrase})
    request = Request(
        f"{base}/search?{query}",
        headers={"Accept": "application/json"},
    )
    with urlopen(request, timeout=5) as response:
        data = json.load(response)
    return sorted(
        {item["id"] for item in data["items"] if item["available"] is True}
    )
