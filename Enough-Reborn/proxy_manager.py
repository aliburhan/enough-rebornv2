import requests
from random import choice

class ProxyManager:
    def __init__(self):
        self.proxies = []
        self.refresh_proxies()

    def refresh_proxies(self):
        """Fetches fresh proxies from public sources."""
        try:
            print("Proxyler güncelleniyor, lütfen bekleyiniz...")
            urls = [
                "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all",
                "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
                "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt"
            ]
            
            fetched_proxies = set()
            for url in urls:
                try:
                    r = requests.get(url, timeout=5)
                    if r.status_code == 200:
                        for line in r.text.splitlines():
                            line = line.strip()
                            if line and ":" in line:
                                fetched_proxies.add(line)
                except Exception:
                    pass
            
            self.proxies = list(fetched_proxies)
            print(f"{len(self.proxies)} adet proxy bulundu.")
        except Exception as e:
            print(f"Proxy hatası: {e}")
            self.proxies = []

    def get_proxy(self):
        """Returns a formatted proxy dict for requests, or None if no proxies available."""
        if not self.proxies:
            return None
        
        proxy = choice(self.proxies)
        return {
            "http": f"http://{proxy}",
            "https": f"http://{proxy}"
        }
