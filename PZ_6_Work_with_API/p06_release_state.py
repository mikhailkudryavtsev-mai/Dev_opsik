import requests

INSTANCES = ("ferry-a", "ferry-b")


def release_state(base, run_id, sha):
    response = requests.get(f"{base}/runs/{run_id}", timeout=(2, 5))
    if response.status_code != 200:
        return "UNKNOWN"
    try:
        run = response.json()
    except ValueError:
        return "UNKNOWN"
    if not isinstance(run, dict) or run.get("head_sha") != sha:
        return "UNKNOWN"

    status = run.get("status")
    conclusion = run.get("conclusion")
    if status in ("queued", "in_progress") and conclusion is None:
        return "WAIT"
    if status == "completed" and conclusion in ("failure", "cancelled", "timed_out"):
        return "HOLD"
    if status != "completed" or conclusion != "success":
        return "UNKNOWN"

    response = requests.get(
        f"{base}/api/v1/query",
        params={"query": 'up{job="ferry"}'},
        timeout=(2, 5),
    )
    if response.status_code != 200:
        return "UNKNOWN"
    try:
        doc = response.json()
        if doc["status"] != "success" or doc["data"]["resultType"] != "vector":
            return "UNKNOWN"
        rows = doc["data"]["result"]
    except (ValueError, KeyError, TypeError):
        return "UNKNOWN"

    values = []
    for instance in INSTANCES:
        matching = [
            row for row in rows
            if isinstance(row, dict)
            and isinstance(row.get("metric"), dict)
            and row["metric"].get("instance") == instance
        ]
        value = None
        if len(matching) == 1:
            try:
                value = matching[0]["value"][1]
            except (KeyError, IndexError, TypeError):
                value = None
        values.append(value)

    if "1" in values:
        return "READY"
    if values == ["0", "0"]:
        return "HOLD"
    return "UNKNOWN"
