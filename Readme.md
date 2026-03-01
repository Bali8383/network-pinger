# 🌐 Automated Network Status Monitor

## 👨‍💻 Developer Profile
**Balázs Kovács** – *IT Support & System Administration Student (Ensign College)*

### 📝 Overview
A lightweight, cross-platform Python script designed to automate network connectivity checks. This tool systematically pings a list of critical IP addresses, local routers, and websites to verify their operational status (UP/DOWN) and outputs the diagnostic results.

### 🛠️ Technologies Used
* **Language:** Python 3
* **Standard Libraries:** `os`, `platform`, `datetime` *(Zero external dependencies required)*

### 💡 Key IT Support & SysAdmin Skills Demonstrated
1. **Network Fundamentals:** Practical application of the ICMP echo request (ping) protocol to rapidly diagnose network reachability.
2. **Cross-Platform Scripting:** Implemented logical checks using the `platform` module to ensure the script automatically adapts its system commands depending on whether it runs on a Windows or Linux/macOS environment.
3. **Proactive Monitoring:** Demonstrates the shift from reactive troubleshooting to automated system health checks, a core philosophy in modern IT Support.
4. **OS-Level Interaction:** Utilized the `os` module to execute low-level system commands directly from a Python environment.

### 🎯 Why This Matters for IT Support
Level 1 and Level 2 support engineers frequently need to verify if a server, router, or network segment is reachable. Doing this manually for dozens of endpoints is inefficient. This script showcases my ability to write clean, zero-dependency automation tools that save time and provide immediate, readable diagnostics for IT teams.

### 🚀 How to Run the Tool
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/Bali8383/network-pinger.git](https://github.com/Bali8383/network-pinger.git)
Navigate to the project folder and run the script directly (No pip install needed!):

Bash
python network_pinger.py