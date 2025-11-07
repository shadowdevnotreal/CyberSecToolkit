import glob
import json
import os
from datetime import datetime
from typing import Optional

TEMPLATE = """# Cybersecurity Toolkit Report

Generated: {generated}

## Inventory (latest)
{inventory_section}

## Recon (latest)
{recon_section}

## Connectivity (manual notes)
- Run: `python -m toolkit check --target <host> ...` and paste table into this section.

---
*Student-safe; mapped to NIST CSF — see docs/nist-mapping.md*
"""

def _latest(pattern: str) -> Optional[str]:
    files = sorted(glob.glob(pattern))
    return files[-1] if files else None

def save_report(out_path: str) -> str:
    inv_path = _latest("reports/inventory-*.json")
    recon_path = _latest("reports/recon-*.json")

    def fmt_json(path):
        if not path:
            return "_No data found yet. Run the command to generate artifacts._"
        try:
            data = json.loads(open(path).read())
            return f"`{os.path.basename(path)}`\n\n```json\n{json.dumps(data, indent=2)}\n```"
        except Exception as e:
            return f"_Error reading {path}: {e}_"

    md = TEMPLATE.format(
        generated=datetime.utcnow().isoformat() + "Z",
        inventory_section=fmt_json(inv_path),
        recon_section=fmt_json(recon_path),
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as f:
        f.write(md)
    return out_path
