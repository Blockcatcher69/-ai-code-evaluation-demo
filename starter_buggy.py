import requests


def get_grid_status(url):
    # Intentionally flawed: no timeout, status check, or payload validation.
    response = requests.get(url)
    data = response.json()
    return {"status": data["status"], "load_mw": float(data["load_mw"])}
