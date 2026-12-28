import logging
import requests

def run(domain):
    tech_info = {}
    urls = [f"https://{domain}", f"http://{domain}"]  # Try HTTPS first
    headers = {
        "User-Agent": "Mozilla/5.0 (ReconTool)"
    }

    for url in urls:
        try:
            logging.debug(f"[Tech Detection] Attempting to fetch headers from: {url}")
            response = requests.get(url, headers=headers, timeout=5, allow_redirects=True, verify=False)

            tech_info["URL"] = url
            tech_info["Status Code"] = response.status_code
            tech_info["Server"] = response.headers.get("Server", "Unknown")
            tech_info["X-Powered-By"] = response.headers.get("X-Powered-By", "Unknown")

            logging.info(f"[Tech Detection] Server: {tech_info['Server']}, X-Powered-By: {tech_info['X-Powered-By']}")
            return tech_info
        except requests.exceptions.SSLError as ssl_err:
            logging.warning(f"[Tech Detection] SSL error at {url}: {ssl_err}")
        except requests.exceptions.RequestException as e:
            logging.warning(f"[Tech Detection] Request failed at {url}: {e}")

    logging.error("[Tech Detection] All attempts failed.")
    return {"Error": "Could not detect technologies (all URL attempts failed)"}
