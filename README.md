# Ubuntu Image Fetcher

A Python script inspired by Ubuntu philosophy for mindfully collecting images from the web.

## Description

This tool allows you to fetch images from the internet, save them in an organized directory, and handle errors gracefully. It embodies the Ubuntu principles of community, respect, and sharing.

## Features
- Prompts for one or more image URLs
- Creates a `Fetched_Images` directory if it doesn't exist
- Downloads images using the `requests` library
- Checks for HTTP errors and handles them respectfully
- Extracts filenames from URLs or generates one if missing
- Saves images in binary mode
- Prevents duplicate downloads
- Checks important HTTP headers (content type, size)
- Skips unsupported or oversized files

## Usage

1. Ensure you have Python 3.6+ and the `requests` library installed.
2. Run the script:
   ```powershell
   python ubuntu_image_fetcher.py
   ```
3. Enter image URLs (one per line). Press Enter on a blank line to finish.
4. Images will be saved in the `Fetched_Images` directory.

## Example Output
```
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Enter image URLs (one per line). Enter a blank line to finish:
https://example.com/ubuntu-wallpaper.jpg
✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to Fetched_Images/ubuntu-wallpaper.jpg

Connection strengthened. Community enriched.
Total images fetched: 1
```

## Ubuntu Principles
- **Community:** Connects to the wider web community
- **Respect:** Handles errors gracefully
- **Sharing:** Organizes fetched images for later sharing
- **Practicality:** Serves a real need

## License
This project is for educational purposes.

---
"A person is a person through other persons." - Ubuntu philosophy
