"""Browse deonlinedrogist.nl via UCP catalog search. Usage: python search.py <query>"""
import json, sys, urllib.request

ENDPOINT = "https://www.deonlinedrogist.nl/ucp/catalog/search"
PROFILE = "https://raw.githubusercontent.com/whchien/ucp-test/main/user.json"


def search(query):
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps({"query": query}).encode(),
        headers={"Content-Type": "application/json", "UCP-Agent": f'profile="{PROFILE}"',
                 "User-Agent": "ucp-test/0.1"},  # Cloudflare 403s the default Python-urllib UA
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["products"]


def fmt(p):
    v = p["variants"][0]
    price = v["price"]["amount"] / 100  # ponytail: assumes EUR minor units, first variant only
    stock = "" if v.get("availability", {}).get("available") else "  (out of stock)"
    return f"€{price:7.2f}  {p['title']}{stock}\n          {p['url']}"


if __name__ == "__main__":
    for p in search(" ".join(sys.argv[1:]) or "shampoo"):
        print(fmt(p))
