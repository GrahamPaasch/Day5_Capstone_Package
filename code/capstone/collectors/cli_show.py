from netmiko import ConnectHandler

def run_show(host: str, username: str, password: str, device_type: str, command: str, secret: str = '', port: int = 22) -> str:
    conn = ConnectHandler(
        device_type=device_type,
        host=host,
        username=username,
        password=password,
        port=port,
        fast_cli=False,
        global_delay_factor=1.0
    )
    try:
        if secret:
            conn.enable()
        conn.send_command("terminal length 0", expect_string=r"#|>")
        return conn.send_command(command, expect_string=r"#|>")
    finally:
        conn.disconnect()