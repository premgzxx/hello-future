from urllib.parse import urlparse 
import http.client
import json

def fetch(url):
    try:
        parsed = urlparse(url)
        if not parsed.hostname:
            raise ValueError("no host")

        path = parsed.path or "/"
        if parsed.query:
            path = path + "?" + parsed.query

        conn= http.client.HTTPSConnection(parsed.hostname, timeout = 5)
        conn.request("GET", path)
        response = conn.getresponse()

        result = {
            "status": response.status,
            "content-type": response.getheader("Content-Type", ""),
            "body": response.read(),
        }
        conn.close()
        return result

    except(http.client.HTTPException, OSError, ValueError):
        return {"status": None, "content-type": "", "body": b""}

def describe(url):
    x = fetch(url)
    if x['status'] is None:
        print("could not reach")
        return 

    #x['body'] has bytes that's why we are decoding it!
    text = x["body"].decode("utf-8", errors="replace")

    print(f"status:       {x['status']}")
    print(f"content-type: {x['content-type']}")
    print(f"length:       {len(x["body"])} bytes")
    print(f"body preview: {text[:100]}")


def read_json(url):
    mew = fetch(url)
    if mew['status'] is None:
        print("could not reach")
        return 
    
    if not mew['content-type'].startswith("application/json"):
        print("not json") 
        return 
    try:
        decode = mew['body'].decode('utf-8', errors='replace')
        body = json.loads(decode) 

    except json.JSONDecodeError:
        print("bad json")
        return {}
             
    print(type(body))
    print(list(body.keys()))
    return body
    
def three_urls():
    urls = ("https://example.com/", "https://httpbin.org/json", "https://httpbin.org/html")
    for url in urls: 
        print(" === url ===")
        describe(url)

    read_json("https://httpbin.org/json") 

def main():
    try:
        print("1. Describe a URL")
        print("2. Test 3 urls")
        print("3. Read JSON from URL")
        print("4. Quit")
        try:
            choice = int(input("choice: "))
        except ValueError:
            print("invalid choice")
            return 
    
        if choice == 1:
            url = input("URL: ").strip()
            if not url:
                print("url wanted")
                return 
            describe(url)

        elif choice == 2:
            three_urls()

        elif choice == 3:
            url = input("URL: ").strip()
            if not url:
                print("url wanted")
                return 
            read_json(url)

        elif choice == 4:
            print("bye") 

        else:
            print("enter number(1-4).")
            return 

    except KeyboardInterrupt:
        print("...")     

if __name__ == "__main__":
    main()
             