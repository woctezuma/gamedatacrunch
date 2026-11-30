import requests

DEFAULT_TIMEOUT = 30
USER_AGENT = "gamedatacrunch (https://github.com/woctezuma/gamedatacrunch)"


def get_api_url():
    api_url = "https://www.gamedatacrunch.com"

    return api_url


def get_api_endpoint():
    api_endpoint = "/api/steam/catalog"

    return api_endpoint


def download(url=None, timeout=DEFAULT_TIMEOUT):
    if url is None:
        url = get_api_url() + get_api_endpoint()

    headers = {"User-Agent": USER_AGENT}

    response = requests.get(url=url, headers=headers, timeout=timeout)
    response.raise_for_status()

    data = response.json()

    return data


if __name__ == "__main__":
    data = download()
