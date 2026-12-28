import logging
import dns.resolver

def run(domain):
    records = {}
    try:
        for rtype in ["A", "MX", "TXT", "NS"]:
            try:
                logging.debug(f"[DNS] Resolving {rtype} records for {domain}")
                answers = dns.resolver.resolve(domain, rtype)
                records[rtype] = [r.to_text() for r in answers]
            except Exception as e:
                logging.warning(f"[DNS] Failed to resolve {rtype} for {domain}: {e}")
                records[rtype] = f"Error: {e}"
        return records
    except Exception as e:
        logging.error(f"[DNS] General DNS resolution error: {e}")
        return {"error": str(e)}
