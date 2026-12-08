# parse_qs returns lists as values because it is by design.
from urllib.parse import parse_qs, urlparse
url = ""
query = urlparse(url).query

parsed = parse_qs("name=prem&city=ktm&tag=a&tag=b")
print(parsed)
print(parsed["tag"])

