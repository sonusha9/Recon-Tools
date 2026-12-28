import tkinter as tk
from tkinter import messagebox, scrolledtext
import threading
import os
from datetime import datetime

# Import your modules
from modules import whois_lookup, dns_enum, subdomain_enum, port_scan, banner_grab, tech_detect

# ----------------- Report Saving Logic -----------------
def generate_report(domain, results):
    timestamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    report_dir = "reports"
    os.makedirs(report_dir, exist_ok=True)
    report_path = os.path.join(report_dir, f"recon_{domain}_{timestamp}.txt")

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f"Reconnaissance Report for {domain}\n")
        f.write(f"Generated on: {timestamp}\n\n")
        for section, content in results.items():
            f.write(f"--- {section.upper()} ---\n")
            f.write(f"{content}\n\n")
    return report_path

# ----------------- Recon Logic -----------------
def run_recon():
    domain = entry.get().strip()
    if not domain:
        messagebox.showwarning("Input Error", "Please enter a domain.")
        return

    run_btn.config(text="Recon in progress. Please wait...", state=tk.DISABLED)
    output.config(state=tk.NORMAL)
    output.delete(1.0, tk.END)
    output.insert(tk.END, f"[+] Recon started on: {domain}\n\n")

    results = {}

    try:
        if whois_var.get():
            output.insert(tk.END, "[WHOIS Lookup]\n", "header")
            data = whois_lookup.run(domain)
            results["WHOIS"] = data
            output.insert(tk.END, data + "\n\n")

        if dns_var.get():
            output.insert(tk.END, "[DNS Enumeration]\n", "header")
            data = dns_enum.run(domain)
            results["DNS"] = data
            for key, val in data.items():
                output.insert(tk.END, f"{key}: {val}\n")
            output.insert(tk.END, "\n")

        if sub_var.get():
            output.insert(tk.END, "[Subdomain Enumeration]\n", "header")
            data = subdomain_enum.run(domain)
            results["Subdomains"] = '\n'.join(data)
            for sub in data:
                output.insert(tk.END, f"{sub}\n")
            output.insert(tk.END, "\n")

        if port_var.get():
            output.insert(tk.END, "[Port Scanning]\n", "header")
            data = port_scan.run(domain)
            results["Open Ports"] = ', '.join(map(str, data))
            output.insert(tk.END, f"Open Ports: {data}\n\n")
        else:
            data = []

        if banner_var.get() and port_var.get():
            output.insert(tk.END, "[Banner Grabbing]\n", "header")
            banners = banner_grab.run(domain, data)
            banner_text = ""
            for port, banner in banners.items():
                brief = banner.splitlines()[0] if isinstance(banner, str) else banner
                banner_text += f"{port}: {brief}\n"
                output.insert(tk.END, f"{port}: {brief}\n")
            results["Banners"] = banner_text
            output.insert(tk.END, "\n")

        if tech_var.get():
            output.insert(tk.END, "[Technology Detection]\n", "header")
            tech = tech_detect.run(domain)
            tech_text = ""
            for key, val in tech.items():
                tech_text += f"{key}: {val}\n"
                output.insert(tk.END, f"{key}: {val}\n")
            results["Technologies"] = tech_text

        output.insert(tk.END, f"\n[+] Recon completed successfully.\n", "footer")

        report_path = generate_report(domain, results)
        output.insert(tk.END, f"[+] Report saved to: {report_path}\n Thank you for using the tool. Follow me on github @mtalhattari", "footer")
        messagebox.showinfo("Report Saved", f"Recon report saved to:\n{report_path}. \nThank you for using the tool. Follow me on github @mtalhattari.")

    except Exception as e:
        output.insert(tk.END, f"[ERROR] {e}\n")

    output.config(state=tk.DISABLED)
    run_btn.config(text="▶ Run Recon", state=tk.NORMAL)

def start_recon_thread():
    threading.Thread(target=run_recon).start()

# ----------------- GUI Setup -----------------
root = tk.Tk()
root.title("Recon Tool By git@mtalhattari")
root.geometry("1024x768")
root.configure(bg="#121212")

tk.Label(root, text="🔎 Reconnaissance Tool", fg="#39ff14", bg="#121212", font=("Consolas", 20, "bold")).pack(pady=10)

domain_frame = tk.Frame(root, bg="#121212")
domain_frame.pack(pady=5)

tk.Label(domain_frame, text="Target Domain:", fg="white", bg="#121212", font=("Consolas", 12)).grid(row=0, column=0, padx=10)
entry = tk.Entry(domain_frame, width=40, font=("Consolas", 12))
entry.grid(row=0, column=1, padx=10)

# ----------------- Feature Checkboxes -----------------
features_frame = tk.Frame(root, bg="#121212")
features_frame.pack(pady=5)

whois_var = tk.BooleanVar(value=True)
dns_var = tk.BooleanVar(value=True)
sub_var = tk.BooleanVar(value=True)
port_var = tk.BooleanVar(value=True)
banner_var = tk.BooleanVar(value=True)
tech_var = tk.BooleanVar(value=True)

tk.Checkbutton(features_frame, text="WHOIS", variable=whois_var, fg="white", bg="#121212", selectcolor="#39ff14", font=("Consolas", 10)).grid(row=0, column=0, padx=10)
tk.Checkbutton(features_frame, text="DNS", variable=dns_var, fg="white", bg="#121212", selectcolor="#39ff14", font=("Consolas", 10)).grid(row=0, column=1, padx=10)
tk.Checkbutton(features_frame, text="Subdomains", variable=sub_var, fg="white", bg="#121212", selectcolor="#39ff14", font=("Consolas", 10)).grid(row=0, column=2, padx=10)
tk.Checkbutton(features_frame, text="Ports", variable=port_var, fg="white", bg="#121212", selectcolor="#39ff14", font=("Consolas", 10)).grid(row=0, column=3, padx=10)
tk.Checkbutton(features_frame, text="Banners", variable=banner_var, fg="white", bg="#121212", selectcolor="#39ff14", font=("Consolas", 10)).grid(row=0, column=4, padx=10)
tk.Checkbutton(features_frame, text="Technologies", variable=tech_var, fg="white", bg="#121212", selectcolor="#39ff14", font=("Consolas", 10)).grid(row=0, column=5, padx=10)

# ----------------- Run Button -----------------
run_btn = tk.Button(root, text="▶ Run Recon", command=start_recon_thread, bg="#39ff14", fg="black",
                    font=("Consolas", 12, "bold"), width=20, pady=5)
run_btn.pack(pady=10)

# ----------------- Output Console -----------------
output = scrolledtext.ScrolledText(root, width=100, height=24, bg="black", fg="#39ff14", font=("Consolas", 10))
output.pack(padx=10, pady=10)
output.tag_configure("header", foreground="#00ffff", font=("Consolas", 10, "bold"))
output.tag_configure("footer", foreground="#00ff88", font=("Consolas", 10, "bold"))
output.config(state=tk.DISABLED)

root.mainloop()
