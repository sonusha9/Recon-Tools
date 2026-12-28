import logging
import requests

def run(domain):
    try:
        logging.debug(f"[Subdomains] Querying crt.sh for subdomains of {domain}")
        url = f"https://crt.sh/?q=%25.{domain}&output=json"
        response = requests.get(url)
        subdomains = set()
        if response.status_code == 200:
            data = response.json()
            for entry in data:
                name_value = entry.get("name_value")
                if name_value:
                    for sub in name_value.split("\n"):
                        subdomains.add(sub.strip())
        logging.info(f"[Subdomains] Found {len(subdomains)} subdomains.")
        return list(subdomains)
    except Exception as e:
        logging.error(f"[Subdomains] Error: {e}")
        return [f"Subdomain Enumeration Error: {e}"]
