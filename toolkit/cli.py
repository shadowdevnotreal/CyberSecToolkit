import ipaddress
import json
import os
import socket
import sys
import time
from pathlib import Path
from typing import List, Optional

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from .connectivity import run_connectivity_checks
from .inventory import collect_inventory
from .recon import safe_recon
from .report import save_report

console = Console()

def _banner():
    console.print(Panel.fit("[bold cyan]Cybersecurity Toolkit[/] — student-safe utilities", border_style="cyan"))

@click.group(context_settings=dict(help_option_names=['-h','--help']))
@click.option("--quiet", is_flag=True, help="Reduce output verbosity.")
def cli(quiet):
    """Student-safe blue-team & light recon helpers."""
    if not quiet:
        _banner()

@cli.command()
@click.option("--target", "-t", multiple=True, help="Host/IP to check (repeatable).")
def check(target: List[str]):
    """Connectivity test: DNS resolve, HTTP reachability, TCP 80/443/53."""
    results = run_connectivity_checks(list(target))
    table = Table(title="Connectivity Results")
    table.add_column("Target")
    table.add_column("DNS")
    table.add_column("TCP 80")
    table.add_column("TCP 443")
    table.add_column("TCP 53")
    table.add_column("HTTP GET")

    for r in results:
        table.add_row(r['target'], r['dns'], r['tcp80'], r['tcp443'], r['tcp53'], r['http'])
    console.print(table)

@cli.command()
@click.option("--scope", help="CIDR to scan (e.g., 192.168.1.0/30). REQUIRED unless --target used.")
@click.option("--target", "-t", multiple=True, help="Specific host(s) to scan (repeatable).")
@click.option("--top", type=int, default=50, show_default=True, help="Top N ports to scan safely.")
@click.option("--rate", type=int, default=100, show_default=True, help="Max TCP connects per minute (polite).")
@click.option("--consent", is_flag=True, help="Confirm you have authorization for non-local scanning.")
def recon(scope: Optional[str], target: List[str], top: int, rate: int, consent: bool):
    """Light host & port discovery with guardrails."""
    if not scope and not target:
        console.print("[red]Error:[/] Provide --scope or --target.")
        sys.exit(2)

    # Consent requirement for non-RFC1918 ranges unless explicit targets
    if scope:
        try:
            net = ipaddress.ip_network(scope, strict=False)
        except Exception as e:
            console.print(f"[red]Invalid scope:[/] {e}")
            sys.exit(2)
        if not net.is_private and not consent:
            console.print("[red]Consent required[/]: use --consent to confirm authorization for non-private ranges.")
            sys.exit(2)

    out = safe_recon(scope=scope, targets=list(target), top_n=top, rate_per_min=rate)
    console.print(Panel.fit(f"Scanned hosts: {len(out)}", border_style="green"))
    for host, info in out.items():
        ports = ", ".join(str(p) for p in info.get('open_ports', [])) or "(none)"
        console.print(f"[bold]{host}[/]: open ports → {ports}")

    # Save raw session
    Path("reports").mkdir(exist_ok=True)
    ts = int(time.time())
    with open(f"reports/recon-{ts}.json", "w") as f:
        json.dump(out, f, indent=2)
    console.print(f"[green]Saved[/] raw JSON: reports/recon-{ts}.json")


@cli.command()
def inventory():
    """Collect local system/network facts for baseline."""
    data = collect_inventory()
    table = Table(title="Local Inventory Baseline")
    table.add_column("Key")
    table.add_column("Value")
    for k, v in data.items():
        table.add_row(k, str(v))
    console.print(table)

    Path("reports").mkdir(exist_ok=True)
    ts = int(time.time())
    with open(f"reports/inventory-{ts}.json", 'w') as f:
        json.dump(data, f, indent=2)
    console.print(f"[green]Saved[/] inventory: reports/inventory-{ts}.json")


@cli.command()
@click.option("--out", type=click.Path(), default="reports/report.md", show_default=True, help="Markdown output path.")
def report(out):
    """Generate a Markdown report from latest JSON artifacts in ./reports."""
    path = save_report(out_path=str(out))
    console.print(f"[green]Report written:[/] {path}")
