from dataclasses import dataclass
from typing import List, Dict, Any
import csv
import yaml
import os

@dataclass
class Device:
    hostname: str
    mgmt_ip: str
    os: str
    platform: str
    driver: str
    username: str
    password: str
    ssh_port: int = 22
    restconf_port: int = 443
    snmp_version: str = "v2c"
    snmp_community: str = "public"
    ssh_enable_secret: str = ""

def load_inventory(path: str) -> List[Device]:
    ext = os.path.splitext(path)[1].lower()
    devices: List[Device] = []
    if ext in ('.csv',):
        with open(path) as f:
            for row in csv.DictReader(f):
                devices.append(Device(
                    hostname=row['hostname'],
                    mgmt_ip=row['mgmt_ip'],
                    os=row['os'],
                    platform=row.get('platform',''),
                    driver=row.get('driver', row['os']),
                    username=row['username'],
                    password=row['password'],
                    ssh_port=int(row.get('ssh_port',22)),
                    restconf_port=int(row.get('restconf_port',443)),
                    snmp_version=row.get('snmp_version','v2c'),
                    snmp_community=row.get('snmp_community','public'),
                    ssh_enable_secret=row.get('ssh_enable_secret','')
                ))
    elif ext in ('.yml','.yaml'):
        data = yaml.safe_load(open(path))
        for d in data['devices']:
            devices.append(Device(**d))
    else:
        raise ValueError(f"Unsupported inventory format: {ext}")
    return devices