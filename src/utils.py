import requests
from google.cloud import secretmanager

def get_external_ip() -> str:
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

def get_api_key(project_id: str, provider: str) -> str:
    name = f"{provider}-api-key"
    with secretmanager.SecretManagerServiceClient() as client:
        response = client.access_secret_version(
            request = {
                "name": f"projects/{project_id}/secrets/{name}/versions/latest"
            }
        )
    return response.payload.data.decode('utf-8').strip()