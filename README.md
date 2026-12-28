# 🔎 Recon Tool

A powerful and modular reconnaissance tool built with Python and Tkinter GUI, designed for information gathering on a target domain. It supports WHOIS lookup, DNS enumeration, subdomain enumeration, port scanning, banner grabbing, and technology detection.

---

## 📌 Features

- ✅ WHOIS Lookup  
- ✅ DNS Enumeration  
- ✅ Subdomain Enumeration  
- ✅ Port Scanning  
- ✅ Banner Grabbing  
- ✅ Technology Detection  
- ✅ GUI and CLI support  
- ✅ Generates detailed reports in the `reports/` folder  

---

## 🛠️ Installation

```bash
git clone https://github.com/yourusername/recon_tool.git
cd recon_tool
```
Create a virtual environment and install dependencies:
```
python3 -m venv myenv
source myenv/bin/activate
pip install -r requirements.txt
```

## 🚀 Usage

### ▶ CLI Mode

```bash
python recon.py <domain> [options]
```

| Option         | Description                            |
| -------------- | -------------------------------------- |
| `--whois`      | Perform WHOIS lookup                   |
| `--dns`        | Perform DNS enumeration                |
| `--subdomains` | Enumerate subdomains                   |
| `--ports`      | Scan common ports                      |
| `--banners`    | Grab service banners (needs `--ports`) |
| `--tech`       | Detect technologies                    |
| `--verbose`    | Enable verbose logging                 |
| `--debug`      | Enable debug logging                   |

Example:
```bash
python recon.py facebook.com --whois --dns --ports --banners
```

### 🖥️ GUI Mode
```bash
python gui.py
```
1. Enter the target domain.
2. Select which recon features you want to run.
3. Click on ▶ Run Recon.
4. Output will be shown in the console, and a report will be saved in the reports/ folder.

### 📁 Project Structure
```
recon_tool/
│
├── recon.py               # CLI interface
├── gui.py                 # GUI interface
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── modules/               # Recon modules
│   ├── whois_lookup.py
│   ├── dns_enum.py
│   ├── subdomain_enum.py
│   ├── port_scan.py
│   ├── banner_grab.py
│   └── tech_detect.py
├── reports/               # Saved recon reports
└── logs/                 
```

### 📄 Sample Output
#### GUI Preview:
![image](https://github.com/user-attachments/assets/354f1622-1d48-4251-a1a4-5dea377fbac5)

#### Sample Report Output:
```
--- WHOIS ---
Registrar: XYZ Inc.
Creation Date: 2000-10-10
...

--- DNS ---
A: 93.184.216.34  
MX: mail.example.com  
...

--- Open Ports ---
22, 80, 443

--- Banners ---
22: OpenSSH 7.4  
80: Apache 2.4.29  

--- Technologies ---
CMS: WordPress  
JS Framework: jQuery  
...
```
### 📑 License
This project is licensed under the [MIT License](./LICENSE) — feel free to use, modify, and share!

### 🙌 Acknowledgements
Built with 💻 and ☕ by Muhammad Talha Attari.


