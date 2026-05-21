import requests
import urllib3

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)


# ==========================================
# Upload File
# ==========================================

def upload_file(file_path):

    url = "https://127.0.0.1:5000/upload"

    with open(file_path, "rb") as file:

        files = {
            "file": file
        }

        response = requests.post(
            url,
            files=files,
            verify=False
        )

    return response.status_code == 200


# ==========================================
# Download File
# ==========================================

def download_file(filename):

    url = f"https://127.0.0.1:5000/download/{filename}"

    response = requests.get(
        url,
        verify=False
    )

    if response.status_code == 200:

        save_path = "downloaded_sample.enc"

        with open(save_path, "wb") as file:

            file.write(response.content)

        return save_path

    return None