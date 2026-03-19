import requests
from urllib.parse import urljoin, urlparse, parse_qs, urlencode

def test_url_xss(url, payload):
    parsed = urlparse(url)
    queries = parse_qs(parsed.query)

    for key in queries:
        queries[key] = payload

    new_query = urlencode(queries, doseq=True)
    test_url = parsed._replace(query=new_query).geturl()

    response = requests.get(test_url)

    if payload in response.text:
        return test_url