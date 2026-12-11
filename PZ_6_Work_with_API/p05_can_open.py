import requests


def can_open(base, key, media_type):
    response = requests.head(
        f"{base}/assets/{key}", timeout=(2, 5), allow_redirects=False
    )
    if response.status_code == 200:
        length = int(response.headers["Content-Length"])
        actual = response.headers["Content-Type"].split(";")[0].strip().lower()
        return length > 0 and actual == media_type.strip().lower()
    if response.status_code == 404:
        return False
    if response.status_code == 403:
        return None
    response.raise_for_status()
    raise ValueError(f"неожиданный код {response.status_code}")
