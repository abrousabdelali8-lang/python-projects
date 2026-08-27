from urllib.request import urlopen
from urllib.request import URLError

print("=== web page content fetcher ===")

url = "https://example.com"

try:
    print(f"connecting to {url} ...")

    with urlopen(url) as response:
        html_content = response.read().decode("utf-8")

        print("✅ connection successful!\n")
        print("--- first 300 characters of the page ---")
        print(html_content[:300])

except URLError as e:
    print(f"❌ connection failed! reason: {e.reason}")
except Exception as e:
    print(f"❌ an error occurred: {e}")