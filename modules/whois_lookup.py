import logging
import whois

def run(domain):
    try:
        logging.debug(f"[WHOIS] Looking up WHOIS for domain: {domain}")
        result = whois.whois(domain)
        return str(result)
    except Exception as e:
        logging.error(f"[WHOIS] Error: {e}")
        return f"WHOIS Error: {e}"
