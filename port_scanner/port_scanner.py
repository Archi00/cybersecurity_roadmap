import ipaddress
import subprocess
import platform
from concurrent.futures import ThreadPoolExecutor

def ping(ip):
    """
    Ping an IP and return True if alive, False otherwise.
    Works on Windows, Linux, macOS.
    """
    param = "-n" if platform.system().lower() == "windows" else "-c"
    try:
        result = subprocess.run(
            ["ping", param, "1", str(ip)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return result.returncode == 0
    except Exception:
        return False

def scan_network(network, max_workers=100):
    """
    Scan an entire network range.
    network: str (e.g. "192.168.1.0/24")
    """
    alive_hosts = []
    net = ipaddress.ip_network(network, strict=False)
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = executor.map(lambda ip: (ip, ping(ip)), net.hosts())
        for ip, status in results:
            if status:
                alive_hosts.append(str(ip))
                print(f"[+] Host alive: {ip}")
    return alive_hosts

if __name__ == "__main__":
    # Example usage
    network_to_scan = "192.168.1.0/24"
    print(f"Scanning network: {network_to_scan}")
    hosts = scan_network(network_to_scan)
    print("\nAlive hosts:")
    for host in hosts:
        print(host)
