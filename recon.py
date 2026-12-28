import argparse
import logging
import os
from datetime import datetime
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# Import modules
from modules import whois_lookup, dns_enum, subdomain_enum, port_scan, banner_grab, tech_detect

def setup_logging(level):
    logging.basicConfig(
        level=level,
        format='[%(levelname)s] %(message)s'
    )

def generate_report(domain, results):
    timestamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    report_dir = "reports"
    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, f"recon_{domain}_{timestamp}.txt")

    with open(report_path, 'w') as f:
        f.write(f"Reconnaissance Report for {domain}\n")
        f.write(f"Generated on: {timestamp}\n\n")
        for section, content in results.items():
            f.write(f"--- {section.upper()} ---\n")
            f.write(f"{content}\n\n")
    print(f"\n[+] Report saved to: {report_path}")

def main():
    parser = argparse.ArgumentParser(description="Custom Recon Tool")
    parser.add_argument("domain", help="Target domain for reconnaissance")
    parser.add_argument("--whois", action="store_true", help="Perform WHOIS lookup")
    parser.add_argument("--dns", action="store_true", help="Perform DNS enumeration")
    parser.add_argument("--subdomains", action="store_true", help="Enumerate subdomains")
    parser.add_argument("--ports", action="store_true", help="Scan common ports")
    parser.add_argument("--banners", action="store_true", help="Grab service banners")
    parser.add_argument("--tech", action="store_true", help="Detect technologies")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")

    args = parser.parse_args()

    # Determine logging level
    log_level = logging.WARNING
    if args.debug:
        log_level = logging.DEBUG
    elif args.verbose:
        log_level = logging.INFO

    setup_logging(log_level)

    domain = args.domain
    results = {}

    # If no specific module is selected, run all
    run_all = not (args.whois or args.dns or args.subdomains or args.ports or args.banners or args.tech)

    if args.whois or run_all:
        results["WHOIS"] = whois_lookup.run(domain)

    if args.dns or run_all:
        results["DNS"] = dns_enum.run(domain)

    if args.subdomains or run_all:
        results["Subdomains"] = subdomain_enum.run(domain)

    if args.ports or run_all:
        results["Open Ports"] = port_scan.run(domain)

    if args.banners or run_all:
        results["Banners"] = banner_grab.run(domain)

    if args.tech or run_all:
        results["Technologies"] = tech_detect.run(domain)

    generate_report(domain, results)

if __name__ == "__main__":
    main()
