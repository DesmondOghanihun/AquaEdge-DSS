import urllib.request
import os

url = "https://zenodo.org/records/19210095/files/fishpond_dataset_multiclass_2153.csv?download=1"
save_path = r"C:\Aquaculture_Project\data\fishpond_dataset_multiclass_2153.csv"

# Ensure directory exists
os.makedirs(os.path.dirname(save_path), exist_ok=True)

def report_hook(block_num, block_size, total_size):
    downloaded = block_num * block_size
    if total_size > 0:
        percent = min(downloaded / total_size * 100, 100)
        print(f"\rProgress: {percent:.1f}%", end='')

print("Starting download...")
urllib.request.urlretrieve(url, save_path, reporthook=report_hook)
print(f"\nDownload complete: {save_path}")