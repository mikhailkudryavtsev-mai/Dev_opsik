import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def submit_job(base, ref, action):
    body = json.dumps({"ref": ref, "action": action}, ensure_ascii=False).encode("utf-8")
    request = Request(
        f"{base}/jobs",
        data=body,
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=5) as response:
            if response.status != 202:
                raise ValueError(f"неожиданный код {response.status}")
            return str(json.load(response)["job_id"])
    except HTTPError as error:
        if error.code == 422:
            error.close()
            return None
        raise
