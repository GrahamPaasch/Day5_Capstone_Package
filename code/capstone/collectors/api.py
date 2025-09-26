import os
import json
from typing import Dict, Any
import httpx
from ..utils.retries import backoff

OFFLINE = os.getenv('CAPSTONE_OFFLINE') == '1'

def rest_get(host: str, port: int, path: str, auth: tuple, verify: bool = False, retries: int = 3) -> Dict[str, Any]:
    if OFFLINE:
        fixture = os.path.join(os.path.dirname(__file__), '..', 'fixtures', 'restconf', 'sample_interface.json')
        if os.path.exists(fixture):
            return json.load(open(fixture))
        return {'offline': True, 'path': path}
    url = f"https://{host}:{port}{path}"
    for i in range(retries+1):
        try:
            with httpx.Client(timeout=10.0, verify=verify, auth=auth) as client:
                r = client.get(url, headers={'Accept': 'application/yang-data+json'})
                if r.status_code == 200:
                    return r.json()
                elif r.status_code in (429, 500, 502, 503, 504):
                    if i < retries:
                        backoff(i)
                        continue
                r.raise_for_status()
        except Exception:
            if i < retries: backoff(i)
            else: raise
    return {}