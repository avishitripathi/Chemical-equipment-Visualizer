import requests
import os

url = "http://127.0.0.1:8000/api/upload-csv/"
file_path = "sample_equipment_data.csv"

# superuser credentials
username = "Avishi"
password = "myrealbackend2004"

# 1. Check file exists
if not os.path.exists(file_path):
    print("❌ CSV file nahi mili:", file_path)
    exit()

# 2. Send request
with open(file_path, "rb") as f:
    files = {"file": f}
    response = requests.post(
        url,
        files=files,
        auth=(username, password)
    )

# 3. Print full response (VERY IMPORTANT)
print("Status Code:", response.status_code)
print("Raw Response:", response.text)