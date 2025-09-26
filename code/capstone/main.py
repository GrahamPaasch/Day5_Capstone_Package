#!/usr/bin/env python3
import argparse, os, json
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from jinja2 import Template
from inventory import load_inventory
from drivers import cisco_ios, junos
from validators.vlan import check_vlan_exists
from utils.logging_setup import setup_logger

TEMPLATES = {
    'vlan': {
        'cisco_ios': ('templates/cisco_ios/vlan.j2', cisco_ios),
        'junos': ('templates/junos/vlan.j2', junos),
    },
    'iface_desc': {
        'cisco_ios': ('templates/cisco_ios/iface_desc.j2', cisco_ios),
        'junos': ('templates/junos/iface_desc.j2', junos),
    },
    'ospf': {
        'cisco_ios': ('templates/cisco_ios/ospf.j2', cisco_ios),
        'junos': ('templates/junos/ospf.j2', junos),
    }
}

def read_text(path: str) -> str:
    with open(path) as f: return f.read()

def task_on_device(dev, task, params, dry_run, outdir, logger):
    os.makedirs(outdir, exist_ok=True)
    tpl_path, driver_mod = TEMPLATES[task][dev.os]
    tpl_text = read_text(os.path.join(os.path.dirname(__file__), tpl_path))
    candidate = driver_mod.render(tpl_text, **params)
    logger.info(f"{dev.hostname}: rendering template {tpl_path}")
    diff, facts = driver_mod.push_config(dev.mgmt_ip, dev.username, dev.password, candidate, dry_run=dry_run)
    with open(os.path.join(outdir, 'diff.txt'), 'w') as f: f.write(diff or '')
    with open(os.path.join(outdir, 'prepost.json'), 'w') as f: json.dump({'facts': facts}, f, indent=2)
    result = {'hostname': dev.hostname, 'diff': diff, 'facts': facts}
    # Simple validator for VLAN
    if task == 'vlan' and 'vlan_id' in params:
        dtype = 'cisco_ios' if dev.os=='cisco_ios' else 'juniper'  # netmiko device_type
        check = check_vlan_exists(dev.mgmt_ip, dev.username, dev.password, dtype, int(params['vlan_id']), secret=dev.ssh_enable_secret or '')
        with open(os.path.join(outdir, 'validation.json'), 'w') as f: json.dump(check, f, indent=2)
        result['validation'] = check
    return result

def main():
    ap = argparse.ArgumentParser(description='Capstone Orchestrator')
    ap.add_argument('--inventory', default='datasets/inventory.csv')
    ap.add_argument('--mode', choices=['dry-run','apply'], required=True)
    ap.add_argument('--task', choices=['vlan','iface_desc','ospf'], default='vlan')
    ap.add_argument('--vlan-id', type=int)
    ap.add_argument('--vlan-name')
    ap.add_argument('--iface')
    ap.add_argument('--desc')
    ap.add_argument('--process-id')
    ap.add_argument('--network')
    ap.add_argument('--area')
    ap.add_argument('--limit', help='Comma list of hostnames to target')
    ap.add_argument('--workers', type=int, default=4)
    args = ap.parse_args()

    devices = load_inventory(args.inventory)
    if args.limit:
        allow = set([x.strip() for x in args.limit.split(',') if x.strip()])
        devices = [d for d in devices if d.hostname in allow]

    ts = datetime.now().strftime('%Y%m%d-%H%M%S')
    base_out = os.path.join(os.path.dirname(__file__), 'artifacts', ts)
    logger = setup_logger('capstone', base_out)

    params = {}
    if args.task == 'vlan':
        params = {'vlan_id': args.vlan_id or 123, 'vlan_name': args.vlan_name or 'Demo'}
    elif args.task == 'iface_desc':
        params = {'iface': args.iface or 'GigabitEthernet1', 'description': args.desc or 'Managed by Capstone'}
    elif args.task == 'ospf':
        params = {'process_id': args.process_id or 1, 'network': args.network or '10.0.0.0 0.0.0.255', 'area': args.area or 0}

    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = []
        for d in devices:
            outdir = os.path.join(base_out, d.hostname)
            futs.append(ex.submit(task_on_device, d, args.task, params, args.mode=='dry-run', outdir, logger))
        for f in as_completed(futs):
            results.append(f.result())

    print(json.dumps(results, indent=2))

if __name__ == '__main__':
    main()