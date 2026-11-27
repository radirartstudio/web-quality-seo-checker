
import requests
from bs4 import BeautifulSoup


def analyze_website(url):
    response = requests.get(url, timeout=15)
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("title")
    description = soup.find("meta", attrs={"name": "description"})
    h1 = soup.find("h1")

    print("\n--- SEO AUDIT REPORT ---")

    if title and title.text.strip():
        print("PASS: Page title found")
    else:
        print("WARNING: Missing page title")

    if description and description.get("content", "").strip():
        print("PASS: Meta description found")
    else:
        print("WARNING: Missing meta description")

    if h1 and h1.text.strip():
        print("PASS: H1 heading found")
    else:
        print("WARNING: Missing H1 heading")


website = input("Enter website URL: ")

try:
    analyze_website(website)
except requests.RequestException as error:
    print(f"ERROR: Could not access website: {error}")
