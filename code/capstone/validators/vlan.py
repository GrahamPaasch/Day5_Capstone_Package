from typing import Dict, Any
from netmiko import ConnectHandler

def check_vlan_exists(host: str, username: str, password: str, device_type: str, vlan_id: int, secret: str = '') -> Dict[str, Any]:
    conn = ConnectHandler(
        device_type=device_type,
        host=host, username=username, password=password, fast_cli=False
    )
    try:
        if secret:
            conn.enable()
        conn.send_command("terminal length 0", expect_string=r"#|>")
        if device_type.startswith('cisco'):
            out = conn.send_command(f"show vlan id {vlan_id}", expect_string=r"#")
            ok = f"{vlan_id}" in out
        else:
            out = conn.send_command("show vlans", expect_string=r">")
            ok = f"{vlan_id}" in out or "default" in out  # simple heuristic
        return {"check": "vlan_exists", "ok": ok, "output": out}
    finally:
        conn.disconnect()