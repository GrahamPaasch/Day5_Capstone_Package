# Rollback Runbook (VLAN/OSPF)

**If dry‑run diff looks wrong:**
- Do not apply; fix template/vars; re‑run dry‑run.

**If apply partially fails:**
- For NAPALM sessions: call `discard_config()` where supported.
- Cisco IOS: capture `show running-config` pre and post; use saved `diff.txt` to craft compensating change.
- Junos: run `rollback 1` or `rollback 2` as appropriate; validate.

**Always:**
- Announce STOP in comms channel.
- Save artifacts; document root cause in `validation.json`.