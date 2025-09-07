import requests

def download_webpage():
    url = input("Enter the URL to download: ")
    try:
        response = requests.get(url)
        response.raise_for_status()
        filename = "downloaded_page.html"
        with open(filename, "w", encoding=response.encoding) as f:
            f.write(response.text)
        print(f"Web page downloaded and saved as {filename}")
    except requests.RequestException as e:
        print(f"Error downloading the web page: {e}")

if __name__ == "__main__":
    download_webpage()