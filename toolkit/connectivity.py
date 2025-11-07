import socket
import time
from typing import List, Dict
import requests

DEFAULT_TCP_PORTS = [80, 443, 53]

def _tcp_connect(host: str, port: int, timeout: float = 2.0) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except Exception:
        return False

def _dns_ok(host: str) -> bool:
    try:
        socket.getaddrinfo(host, None)
        return True
    except Exception:
        return False

def _http_ok(host: str) -> bool:
    try:
        url = host if host.startswith("http") else f"http://{host}"
        r = requests.get(url, timeout=3)
        return 200 <= r.status_code < 400
    except Exception:
        return False

def run_connectivity_checks(targets: List[str]) -> List[Dict[str, str]]:
    if not targets:
        targets = ["example.com", "1.1.1.1", "8.8.8.8"]
    out = []
    for t in targets:
        dns = "OK" if _dns_ok(t) else "FAIL"
        http = "OK" if _http_ok(t) else "FAIL"
        tcp80 = "OK" if _tcp_connect(t, 80) else "FAIL"
        tcp443 = "OK" if _tcp_connect(t, 443) else "FAIL"
        tcp53 = "OK" if _tcp_connect(t, 53) else "FAIL"
        out.append({"target": t, "dns": dns, "http": http, "tcp80": tcp80, "tcp443": tcp443, "tcp53": tcp53})
        time.sleep(0.05)  # be polite
    return out
