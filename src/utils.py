import requests

def get_external_ip():
    url = (
        "http://metadata.google.internal/computeMetadata/v1/"
        "instance/network-interfaces/0/access-configs/0/external-ip"
    )
    response = requests.get(
        url,
        headers = {"Metadata-Flavor": "Google"},
        timeout = 5
    )
    response.raise_for_status()
    return response.text.strip()