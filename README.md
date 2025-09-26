# Day 5 — Capstone Integration & Demo

This folder contains everything you need to deliver the capstone:

- **Slides**: `slides/day5.html` (open in VS Code and use Live Server to present).
- **Capstone code**: Python package in `code/capstone/` with inventory, collectors (API & SNMP), multi‑vendor change engine (NAPALM), validators, and artifact capture.
- **Ansible**: Playbooks to reproduce the change in check mode with diffs.
- **Datasets**: Starter inventory in CSV/YAML plus an empty SQLite DB.
- **Quizzes**: Day‑5 post‑assessment with detailed answers.
- **Checklists**: Lab readiness, rollback runbook, permissions quick‑fix, performance tips.
- **Cheatsheets**: Quick memory aids for API/HTTP, Netmiko prompts, REST flow, etc.
- **Diagrams**: GNS3 topology and access paths.

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Smoke tests
python code/capstone/smoke_test.py --inventory datasets/inventory.csv

# Dry-run VLAN change
python code/capstone/main.py --mode dry-run --task vlan --vlan-id 123 --vlan-name Demo

# Apply change (after review)
python code/capstone/main.py --mode apply   --task vlan --vlan-id 123 --vlan-name Demo
```

Artifacts are saved under `code/capstone/artifacts/<YYYYMMDD-HHMMSS>/<hostname>/`.

If the lab fails, set `CAPSTONE_OFFLINE=1` to use fixtures (still produces diffs & artifacts).

## Accessibility & Teaching Notes

- Slides are high‑contrast and minimalist with explicit navigation keys to support attention and verbal memory.
- Each section has concise checklists and 3‑item summaries; repeat them aloud at phase boundaries.
- Use the **Parking Lot** slide to capture out‑of‑scope questions and return after the demo.