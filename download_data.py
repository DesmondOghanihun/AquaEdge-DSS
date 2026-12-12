import requests
import os
from pathlib import Path

# Target file URL (Zenodo direct download link)
# Note: The actual download link for this dataset on Zenodo needs to be obtained from the "Download" button on the record page
# The following is an example format; please replace with the actual link you see on the Zenodo page
url = "https://zenodo.org/records/19210095/files/fishpond_dataset_multiclass_2153.csv?download=1"

# Save path (create folder according to your project structure)
save_dir = Path(r"C:\Aquaculture_Project\data")
save_dir.mkdir(parents=True, exist_ok=True)
save_path = save_dir / "fishpond_dataset_multiclass_2153.csv"

def download_file(url, save_path):
    try:
        print(f"Starting download: {url}")
        # stream=True means streaming download, suitable for large files and avoids memory overflow
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()  # Check if HTTP status code is 200

        total_size = int(response.headers.get('content-length', 0))
        print(f"File size: {total_size / 1024:.2f} KB")

        with open(save_path, 'wb') as f:
            downloaded = 0
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    # Simple progress output
                    if total_size > 0:
                        percent = downloaded / total_size * 100
                        print(f"\rProgress: {percent:.1f}%", end='')

        print(f"\nDownload complete: {save_path}")
        print(f"Actual size: {os.path.getsize(save_path) / 1024:.2f} KB")

    except requests.exceptions.RequestException as e:
        print(f"\nDownload failed: {e}")
        # If download fails, check whether the URL is accessible via a browser
        print("Tip: Please open the URL in a browser to confirm whether the file can be downloaded directly")

if __name__ == "__main__":
    download_file(url, save_path)