from urllib.parse import urlencode, urlparse , parse_qs
import http.client
import json

def build_query(params):
    if not params:
        return ""
    return "?" + urlencode(params)

def fetch(url, params=None): 
    parsed = urlparse(url)
    host = parsed.hostname
    port = parsed.port or 443
    path = parsed.path or "/"

    query = build_query(params) if params else ""
    conn = http.client.HTTPSConnection(host, port)
    try:
        conn.request("GET", path + query)
        resp = conn.getresponse()
        body = resp.read()
        content_type = resp.getheader("Content-Type", "")
        return {"status": resp.status, "content_type": content_type, "body": body}
    
    except (http.client.HTTPException, OSError, ValueError):
        return {"status": None, "content_type": "", "body": b""}
    finally:
        conn.close()

def echo_params(params):
    result = fetch("https://httpbin.org/get", params)

    if result["status"] is None:
        print("could not reach httpbin.org")
        return 
    
    data = json.loads(result["body"].decode())
    received = data['args']

    print("Received by server:", received)
    print("Sent:              ", params)
    print("Equal-ish?         ", {k: str(v) for k, v in params.items()} == received)

def parse_url(url):
    parsed = urlparse(url)
    params = parse_qs(parsed.query)
    print(f"path :  {parsed.path}")
    print(f"query: {parsed.query}")
    print(f"params: {params}")

    
def main():
    while True:
        print("\n1. Build a query string")
        print("2. Echo params to httpbin")
        print("3. Parse a URL")
        print("4. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            n = int(input("How many key-value pairs? "))
            params = {}
            for _ in range(n):
                key = input(f"  key {len(params)+1}: ")
                val = input(f"  value for '{key}': ")
                params[key] = val
            print("Query:", build_query(params))

        elif choice == "2":
            n = int(input("How many key-value pairs? "))
            params = {}
            for _ in range(n):
                key = input(f"  key {len(params)+1}: ")
                val = input(f"  value for '{key}': ")
                params[key] = val
            echo_params(params)

        elif choice == "3":
            url = input("URL: ")
            parse_url(url)

        elif choice == "4":
            print("Bye.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nBye.")