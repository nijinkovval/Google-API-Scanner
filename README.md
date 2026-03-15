<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/Security-Scanner-red?style=for-the-badge" alt="Security Scanner">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
</p>

# 🔍 G-Key Scanner

**A Lightning-Fast, Concurrent Google API Key Validator & Impact Analyzer**

G-Key Scanner is a powerful security tool designed to quickly validate exposed Google API keys, identify accessible services, and automatically calculate the potential business impact. Built for bug bounty hunters, penetration testers, and security engineers, it tests a comprehensive list of Google Cloud, Firebase, Maps, and AI services using rapid multithreading.

---

## ✨ Key Features

- 🚀 **Blazing Fast**: Uses Python's `ThreadPoolExecutor` for concurrent service scanning. Tests over 40+ APIs in seconds.
- 🎯 **Impact Focused**: Filters out unauthenticated noise. It exclusively outputs accessible services so you can focus on the real impact.
- 📊 **Severity Rating**: Automatically classifies exposed services (e.g., Cloud Storage, Firebase databases) as `High` or `Medium` severity, determining the overall risk of the leak.
- 📂 **Bulk Scanning**: Supports scanning a single API key or aggressively parsing through a file containing multiple keys.
- 🧹 **Clean Output**: Formatted console tables using `tabulate` for easy reading and screenshotting for reports.

---

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/g-key-scanner.git
   cd g-key-scanner
   ```

2. **Install the required dependencies:**
   ```bash
   pip install requests tabulate
   ```

---

## 🚀 Usage

### Scan a Single Key
Pass the exposed API key directly using the `-k` or `--key` flag:
```bash
python scanner.py -k AIzaSyDs28DTWq...
```

### Scan a List of Keys
Provide a text file containing one API key per line using the `-f` or `--file` flag:
```bash
python scanner.py -f leaked_keys.txt
```

### Default Mode
If no arguments are passed, the script will attempt to scan the `DEFAULT_API_KEY` hardcoded within the script itself:
```bash
python scanner.py
```

---

## 📝 Example Output

```text
[*] Scanning API Key: AIzaSyDs28...PLZH_A
[*] Total Services Scanned: 43
[*] Services Impacted:    4
[*] Overall Severity:     High

[!] Affected Services:
+------------------------+-----------------+------------+
| Service                | Access Status   | Severity   |
+========================+=================+============+
| Cloud Storage          | Accessible      | High       |
+------------------------+-----------------+------------+
| Firebase Dynamic Links | Accessible      | High       |
+------------------------+-----------------+------------+
| Maps Geocoding         | Accessible      | Medium     |
+------------------------+-----------------+------------+
| Translate              | Accessible      | Medium     |
+------------------------+-----------------+------------+
```

---

## ⚠️ Disclaimer

This tool is designed for educational purposes and authorized security testing (e.g., bug bounties, penetration tests) only. The authors are not responsible for any misuse of this tool. Always ensure you have permission to test the targeted API keys.

---

## ☕ Support the Project

If you found this tool useful in your bug bounty hunting or security workflow, consider buying me a coffee! It helps keep the caffeine flowing and the updates coming.

<a href="https://buymeacoffee.com/nijinn" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" style="height: 60px !important;width: 217px !important;" ></a>
