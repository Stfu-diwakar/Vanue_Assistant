import requests


def load_lottie(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
    except Exception:
        return None
    return None
