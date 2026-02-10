import requests
from concurrent.futures import ThreadPoolExecutor

target = "http://github.com"
wordlist = "/usr/share/wordlists/rockyou.txt"
threads = 20

def fuzz(path):
    url = f"{target}/{path.strip()}"
    try:
        r = requests.get(url, timeout=5)
        if r.status_code in [200, 301, 302, 403]:
            print(f"[+] {r.status_code} -> {url}")
    except requests.exceptions.RequestException:
        pass

def main():
    with open(wordlist, "rb") as f:
        paths = [line.decode("latin-1", errors="ignore") for line in f]

    with ThreadPoolExecutor(max_workers=threads) as executor:
        executor.map(fuzz, paths)

if __name__ == "__main__":
    main()
