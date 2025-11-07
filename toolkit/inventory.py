import platform
import socket
from typing import Dict, Any
import psutil

def collect_inventory() -> Dict[str, Any]:
    data = {
        "hostname": socket.gethostname(),
        "fqdn": socket.getfqdn(),
        "os": platform.platform(),
        "boot_time": psutil.boot_time(),
        "users": [u.name for u in psutil.users()],
        "interfaces": {},
        "routes": [],
        "dns_servers": []
    }

    addrs = psutil.net_if_addrs()
    stats = psutil.net_if_stats()
    for ifname, addr_list in addrs.items():
        data["interfaces"][ifname] = {
            "isup": stats.get(ifname).isup if stats.get(ifname) else None,
            "addresses": [{
                "family": str(a.family),
                "address": a.address,
                "netmask": a.netmask,
                "broadcast": getattr(a, 'broadcast', None)
            } for a in addr_list]
        }

    # DNS servers (best-effort)
    try:
        with open('/etc/resolv.conf', 'r') as f:
            data["dns_servers"] = [line.split()[1] for line in f if line.startswith('nameserver')]
    except Exception:
        pass

    # Routes (best-effort)
    try:
        for c in psutil.net_connections(kind='inet'):
            pass  # placeholder to ensure psutil is initialized
    except Exception:
        pass

    return data
