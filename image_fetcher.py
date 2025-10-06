import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(filepath, content):
    if not os.path.exists(filepath):
        return False
    # Compare file hashes
    with open(filepath, 'rb') as existing_file:
        existing_content = existing_file.read()
    return hashlib.md5(existing_content).hexdigest() == hashlib.md5(content).hexdigest()

def fetch_image(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad status codes

        # Check Content-Type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping: URL does not appear to be an image (Content-Type: {content_type})")
            return

        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        if is_duplicate(filepath, response.content):
            print(f"✓ Skipping duplicate image: {filename}")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ Error occurred while processing {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ensure the directory exists
    os.makedirs("Fetched_Images", exist_ok=True)

    # Accept multiple URLs
    urls = input("Enter image URL(s), separated by commas:\n").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
