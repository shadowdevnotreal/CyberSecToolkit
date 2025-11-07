import ipaddress
import socket
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, List, Optional

TOP_PORTS_100 = [ 80,443,22,21,25,110,143,53,3306,3389,5900,8080,139,445,995,993,587,1723,111,2049,23,554,5357,88,389,636,515,1025,1110,1433,1521,8443,8000,7001,5901,5902,5903,8081,10000,32768,49152,49153,49154,49155,49156,49157,5060,5061,8008,8088,17600,27017 ]
# trimmed safe subset; real "top 100" varies by dataset

def _scan_port(host: str, port: int, timeout: float=1.0) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except Exception:
        return False

def _hosts_from_scope(scope: Optional[str], targets: List[str]) -> List[str]:
    hostset: List[str] = []
    if scope:
        net = ipaddress.ip_network(scope, strict=False)
        for ip in net.hosts():
            hostset.append(str(ip))
            if len(hostset) >= 256:   # hard cap for student safety
                break
    hostset.extend(targets)
    return sorted(set(hostset))

def safe_recon(scope: Optional[str], targets: List[str], top_n: int=50, rate_per_min: int=100) -> Dict[str, Dict[str, List[int]]]:
    ports = TOP_PORTS_100[:max(1, min(top_n, len(TOP_PORTS_100)))]
    hosts = _hosts_from_scope(scope, targets)
    out: Dict[str, Dict[str, List[int]]] = {}

    # rate limiting: max connects per minute → sleep between tasks
    delay = max(0.0, 60.0 / max(1, rate_per_min))

    def probe(host, port):
        ok = _scan_port(host, port)
        time.sleep(delay)
        return (host, port, ok)

    with ThreadPoolExecutor(max_workers=32) as ex:
        futures = []
        for h in hosts:
            for p in ports:
                futures.append(ex.submit(probe, h, p))
        for fut in as_completed(futures):
            host, port, ok = fut.result()
            out.setdefault(host, {"open_ports": []})
            if ok:
                out[host]["open_ports"].append(port)

    for h in out:
        out[h]["open_ports"].sort()
    return out
