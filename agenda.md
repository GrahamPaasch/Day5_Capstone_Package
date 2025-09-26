# Day 5 — 2‑Hour Plan (timeboxed)

**T‑0:00 – T‑0:25 — Ready the Lab**
- Run `smoke_test.py` against inventory (SSH, RESTCONF, SNMP).
- Fix creds/privilege modes; reduce concurrency if laggy.
- Confirm REST + SNMP reachability for 1 Cisco & 1 Juniper.

**T‑0:25 – T‑0:40 — Design Review**
- Change window, STOP owner, blast radius (limit list), rollback.
- Evidence artifacts: pre/post, diffs, validation.

**T‑0:40 – T‑1:35 — Build & Run**
- Inventory → collectors (SNMP/API) → normalize to SQLite/JSON.
- Dry‑run VLAN change → review diffs.
- Apply to allow‑list, validate, capture artifacts.

**T‑1:35 – T‑2:00 — Present**
- Each team shows artifacts & lessons learned.