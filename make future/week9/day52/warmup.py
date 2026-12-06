#   NEVER calll response.read() twice becuase- It comsumes the stream:
#Drill 1
from urllib.request import urlopen

with urlopen("https://example.com/") as response:
    body = response.read()
    text = body.decode("utf-8", errors="replace")
    print(text[:200])

#Drill 2:
import json
with urlopen("https://httpbin.org/json") as response:
    print(response.headers["Content-Type"])
    body = response.read()

    text = body.decode("utf-8", errors="replace")

    data = json.loads(text)

    print(data.keys())
    print(data["slideshow"]["title"])

