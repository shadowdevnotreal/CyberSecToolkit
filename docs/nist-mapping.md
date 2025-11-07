# NIST CSF Mapping — Cybersecurity Toolkit

This document maps the Toolkit commands to NIST CSF (v1.1-compatible; broadly aligns with v2 themes).

## Identify (ID)
- **ID.AM-1/2**: Inventory of devices and systems — `inventory`
  - Hostname, interfaces, IPs, routes, default gateway, DNS servers.

## Protect (PR)
- **PR.AT-1**: Awareness and training — All modules include on-screen consent reminders and safe defaults.

## Detect (DE)
- **DE.AE-1**: Establish and manage baselines — Use `inventory` and `check` to form a service-health baseline.
- **DE.CM-1/7**: Monitor networks and endpoints — `recon` (scoped, rate-limited) for light discovery.

## Respond (RS)
- **RS.AN-1**: Analysis — `report` compiles observed results into a Markdown summary for discussion.

## Recover (RC)
- **RC.IM-1**: Improvements — Use reports to refine lab baselines and SOPs.

> Note: This toolkit avoids intrusive actions by design to remain student-safe.
