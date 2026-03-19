from crawler import get_links
import os
import requests
from urllib.parse import urlparse, parse_qs, urlencode

# Load payloads
def load_payloads():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(base_dir, "payloads.txt")

    with open(file_path, "r") as f:
        return f.read().splitlines()

# Save report
def save_report(data):
    with open("report.txt", "a") as f:
        f.write(data + "\n")

# Test URL for XSS
def test_url_xss(url, payloads):
    parsed = urlparse(url)
    queries = parse_qs(parsed.query)

    # Skip if no parameters
    if not queries:
        return None

    for payload in payloads:
        for key in queries:
            test_queries = queries.copy()
            test_queries[key] = payload

            new_query = urlencode(test_queries, doseq=True)
            test_url = parsed._replace(query=new_query).geturl()

            try:
                response = requests.get(test_url, timeout=5)

                if payload in response.text:
                    return test_url   # ✅ return when found

            except:
                pass

    return None  # no vulnerability

# Main function
def main(target):
    payloads = load_payloads()
    links = get_links(target)

    print(f"[+] Found {len(links)} links\n")

    for link in links:
        # Only test links with parameters
        if "?" not in link:
            continue

        print(f"[Scanning] {link}")

        result = test_url_xss(link, payloads)

        if result:
            print(f"[🔥 XSS FOUND] {result}\n")
            save_report(f"XSS Found: {result}")
        else:
            print(f"[SAFE] {link}\n")

if __name__ == "__main__":
    target = input("Enter target URL: ")
    main(target)