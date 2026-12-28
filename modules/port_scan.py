import logging
import socket

def run(domain, ports=[21, 22, 23, 80, 443, 8080]):
    open_ports = []
    logging.debug(f"[Port Scan] Scanning ports for {domain}: {ports}")
    try:
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((domain, port))
                if result == 0:
                    logging.info(f"[Port Scan] Port {port} is open on {domain}")
                    open_ports.append(port)
                sock.close()
            except Exception as e:
                logging.warning(f"[Port Scan] Error scanning port {port}: {e}")
        return open_ports
    except Exception as e:
        logging.error(f"[Port Scan] General error: {e}")
        return [f"Port Scan Error: {e}"]
