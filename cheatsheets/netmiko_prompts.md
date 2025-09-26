# Netmiko Prompt & Privilege Tips

- Always set `global_delay_factor` and explicit `expect_string` when entering enable/config modes.
- Disable paging: Cisco `terminal length 0`, Junos `set cli screen-length 0`.
- Use `fast_cli=True` cautiously; prefer proper timeouts.
- Log sessions to a file for audit.