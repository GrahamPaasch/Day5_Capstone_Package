# Lab Readiness Checklist (15 minutes)

**Environment**
- [ ] VS Code open; Live Server extension running; `slides/day5.html` loads.
- [ ] Python venv active; `pip install -r requirements.txt` completed.
- [ ] SSH keys or passwords accessible; terminal logging enabled.

**Connectivity**
- [ ] Ping management IPs.
- [ ] SSH TCP/22 open: `nc -vz <ip> 22`
- [ ] RESTCONF/HTTPS open: `nc -vz <ip> 443`
- [ ] SNMP UDP/161 reachable (use `snmpwalk` or the provided collector).

**Device Config Prereqs**
- [ ] Cisco: `ip http secure-server`, `restconf`, user with privilege 15 or role.
- [ ] Junos: `set system services netconf ssh`, `set system services rest http port 443`, and user class with `configure` permissions.
- [ ] SNMP: v2c community or v3 user; access-lists allow your jump host.

**Performance**
- [ ] Limit workers (e.g., `--workers 3`).
- [ ] Disable CLI paging and heavy debugs.
- [ ] Close unused packet captures/wireshark.

**Blast Radius**
- [ ] Start with `--limit` list of 1–2 devices; expand in waves.
- [ ] Confirm rollback path per platform.