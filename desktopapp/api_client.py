import requests

BASE_URL = "http://127.0.0.1:8000/api"

# 👇 apna backend ka username/password daalo
USERNAME = "Avishi"
PASSWORD = "myrealbackend2004"

def upload_csv(file_path):
    url = f"{BASE_URL}/upload-csv/"  # backend endpoint
    with open(file_path, 'rb') as f:
        response = requests.post(url, files={"file": f}, auth=(USERNAME, PASSWORD))
    return response.json()

def get_summary():
    url = f"{BASE_URL}/last5-datasets/"  # backend endpoint
    response = requests.get(url, auth=(USERNAME, PASSWORD))
    return response.json()