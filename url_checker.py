from urllib.parse import urlparse


def validate_url(url):
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        return False

    if not parsed.netloc or "." not in parsed.netloc:
        return False

    return True


website = input("Enter website URL: ")

if validate_url(website):
    print("VALID URL")
else:
    print("INVALID URL")