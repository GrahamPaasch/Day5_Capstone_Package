import os
import json
from typing import List, Tuple
from pysnmp.hlapi import *
from ..utils.retries import backoff

OFFLINE = os.getenv('CAPSTONE_OFFLINE') == '1'

def walk(host: str, community: str, oids: List[str], timeout: int = 2, retries: int = 3) -> List[Tuple[str, str]]:
    if OFFLINE:
        fixture = os.path.join(os.path.dirname(__file__), '..', 'fixtures', 'snmp', 'ifTable.json')
        if os.path.exists(fixture):
            data = json.load(open(fixture))
            return [(k, str(v)) for k,v in data.items()]
        return []
    results = []
    for oid in oids:
        for i in range(retries+1):
            try:
                iterator = nextCmd(
                    SnmpEngine(),
                    CommunityData(community, mpModel=1),
                    UdpTransportTarget((host, 161), timeout=timeout, retries=0),
                    ContextData(),
                    ObjectType(ObjectIdentity(oid)),
                    lexicographicMode=False
                )
                for (errorIndication,
                     errorStatus,
                     errorIndex,
                     varBinds) in iterator:
                    if errorIndication:
                        raise Exception(errorIndication)
                    elif errorStatus:
                        raise Exception('%s at %s' % (errorStatus.prettyPrint(),
                                                      errorIndex and varBinds[int(errorIndex)-1][0] or '?'))
                    else:
                        for varBind in varBinds:
                            results.append((str(varBind[0]), str(varBind[1])))
                break
            except Exception:
                if i < retries: backoff(i)
                else: raise
    return results