import requests
import os
from urllib.parse import urlparse

# Maximum allowed image size in bytes (e.g., 10MB)
MAX_IMAGE_SIZE = 10 * 1024 * 1024
# Allowed image content types
ALLOWED_CONTENT_TYPES = {'image/jpeg', 'image/png', 'image/gif', 'image/webp'}


def get_filename_from_url(url):
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename


def is_duplicate(filepath):
    return os.path.exists(filepath)


def fetch_image(url, dest_dir):
    try:
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Check Content-Type header
        content_type = response.headers.get('Content-Type', '')
        if not any(ct in content_type for ct in ALLOWED_CONTENT_TYPES):
            print(f"✗ Skipped (unsupported content type): {content_type}")
            return False, None

        # Check Content-Length header
        content_length = response.headers.get('Content-Length')
        if content_length and int(content_length) > MAX_IMAGE_SIZE:
            print(f"✗ Skipped (file too large: {int(content_length)} bytes)")
            return False, None

        filename = get_filename_from_url(url)
        filepath = os.path.join(dest_dir, filename)

        if is_duplicate(filepath):
            print(f"✗ Skipped (duplicate): {filename}")
            return False, None

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(8192):
                f.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return True, filename

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")
    return False, None


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    print("Enter image URLs (one per line). Enter a blank line to finish:")

    urls = []
    while True:
        url = input()
        if not url.strip():
            break
        urls.append(url.strip())

    if not urls:
        print("No URLs provided. Exiting.")
        return

    dest_dir = "Fetched_Images"
    os.makedirs(dest_dir, exist_ok=True)

    fetched_count = 0
    for url in urls:
        success, _ = fetch_image(url, dest_dir)
        if success:
            fetched_count += 1

    print(f"\nConnection strengthened. Community enriched.")
    print(f"Total images fetched: {fetched_count}")

if __name__ == "__main__":
    main()
