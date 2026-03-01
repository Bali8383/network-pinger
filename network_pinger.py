import os
import platform
from datetime import datetime

def check_network_status(hosts):
    print(f"\n--- 🌐 Automated Network Status Check ---")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Check if the OS is Windows or Linux/Mac to use the correct ping command
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    
    for host in hosts:
        # Run the ping command silently in the background
        response = os.system(f"ping {param} 1 {host} > null 2>&1")
        
        # Check the result (0 means success)
        if response == 0:
            print(f"[SUCCESS] {host} is UP and responding.")
        else:
            print(f"[ERROR]   {host} is DOWN or unreachable!")
            
    print(f"\n-----------------------------------------")

if __name__ == "__main__":
    # List of servers, routers, or websites to monitor
    targets = [
        "8.8.8.8",                  # Google DNS (Internet check)
        "google.com",               # Website check
        "192.168.1.1",              # Typical local router IP
        "offline-server.local"      # Simulated broken server
    ]
    
    check_network_status(targets)