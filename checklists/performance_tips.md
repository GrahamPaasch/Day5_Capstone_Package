# Lag Taming Tips

- Reduce concurrency (e.g., `--workers 2`).
- Prefer NAPALM merge over many small CLI commands.
- Disable CLI paging; avoid `show tech` or huge outputs during demo.
- If VMs: close browsers/captures; allocate sufficient vCPU/RAM to network VMs.
- Use wired connection if possible.