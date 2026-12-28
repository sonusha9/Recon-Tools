import logging
import socket

def run(domain, ports=[80, 443]):
    banners = {}
    logging.debug(f"[Banner Grabbing] Attempting banner grab for {domain}")
    try:
        for port in ports:
            try:
                sock = socket.socket()
                sock.settimeout(2)
                sock.connect((domain, port))
                sock.send(b"HEAD / HTTP/1.1\r\nHost: " + domain.encode() + b"\r\n\r\n")
                banner = sock.recv(1024).decode(errors="ignore")
                banners[port] = banner
                logging.info(f"[Banner Grabbing] Banner from port {port}: {banner.splitlines()[0] if banner else 'No data'}")
                sock.close()
            except Exception as e:
                logging.warning(f"[Banner Grabbing] Error grabbing banner from port {port}: {e}")
                banners[port] = f"Error: {e}"
        return banners
    except Exception as e:
        logging.error(f"[Banner Grabbing] General error: {e}")
        return {"error": str(e)}
