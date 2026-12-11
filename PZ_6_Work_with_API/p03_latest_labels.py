import requests


def latest_labels(base):
    best = {}
    seen = set()
    page = 1
    while page is not None:
        if page in seen:
            raise ValueError(f"страница {page} встретилась повторно")
        seen.add(page)
        response = requests.get(
            f"{base}/feed", params={"page": page}, timeout=(2, 5)
        )
        response.raise_for_status()
        data = response.json()
        for item in data["items"]:
            current = best.get(item["id"])
            if current is None or item["rev"] > current[0]:
                best[item["id"]] = (item["rev"], item["label"])
        page = data["next_page"]
    return {item_id: label for item_id, (_, label) in best.items()}
