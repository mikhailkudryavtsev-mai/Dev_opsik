import requests


def next_ticket(base, item_id):
    response = requests.get(f"{base}/lines/{item_id}", timeout=(2, 5))
    if response.status_code == 404:
        return None
    response.raise_for_status()
    data = response.json()
    waiting = [
        ticket["number"]
        for ticket in data["queue"]
        if ticket["status"] == "waiting"
    ]
    return min(waiting) if waiting else 0
