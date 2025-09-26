from napalm import get_network_driver
from jinja2 import Template

def render(template_text: str, **kwargs) -> str:
    return Template(template_text).render(**kwargs)

def push_config(host: str, username: str, password: str, candidate: str, dry_run: bool = True):
    driver = get_network_driver('junos')
    device = driver(hostname=host, username=username, password=password, optional_args={})
    device.open()
    try:
        device.load_merge_candidate(config=candidate)
        diff = device.compare_config()
        if not dry_run and diff:
            device.commit_config()
        else:
            device.discard_config()
        facts = device.get_facts()
        return diff, facts
    finally:
        device.close()