# Topic: HTTP Requests with Urllib

from urllib.parse import urlencode, urlparse
url = "https://example.com/search?" + urlencode({"q": "python", "page": 1})
parsed = urlparse(url)
print(parsed.netloc, parsed.query)

# Logic:
# urllib.parse builds and decomposes URLs and query strings safely without external libraries.
