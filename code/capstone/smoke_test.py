#!/usr/bin/env python3
import argparse, csv, socket, sys, os
from collectors.cli_show import run_show
from collectors.api import rest_get
from collectors.snmp import walk

def tcp_check(host, port, timeout=2.0):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((host, port)); return True
    except Exception:
        return False
    finally:
        s.close()

def main():
    p = argparse.ArgumentParser(description="Lab smoke test: SSH/RESTCONF/SNMP")
    p.add_argument('--inventory', required=True)
    args = p.parse_args()
    ok = True
    with open(args.inventory) as f:
        for row in csv.DictReader(f):
            host = row['mgmt_ip']
            name = row['hostname']
            print(f"== {name} ({host}) ==")
            ssh = tcp_check(host, int(row.get('ssh_port',22)))
            https = tcp_check(host, int(row.get('restconf_port',443)))
            print(f"SSH:{'OK' if ssh else 'FAIL'} HTTPS:{'OK' if https else 'FAIL'}")
            # Optional lightweight checks
            try:
                r = rest_get(host, int(row.get('restconf_port',443)), '/restconf/data/ietf-interfaces:interfaces', (row['username'], row['password']), verify=False)
                print("REST GET: OK" if r else "REST GET: FAIL (or offline)")
            except Exception as e:
                print(f"REST GET: FAIL ({e})")
            try:
                snmp = walk(host, row.get('snmp_community','public'), ['1.3.6.1.2.1.2.2.1.10'])  # ifInOctets
                print("SNMP walk: OK" if snmp else "SNMP walk: FAIL (or offline)" )
            except Exception as e:
                print(f"SNMP walk: FAIL ({e})")
            ok = ok and ssh and https
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()