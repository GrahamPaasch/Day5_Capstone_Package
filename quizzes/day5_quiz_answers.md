# Answers with Explanations

1) **c) PUT** — Idempotent; sets resource to a known state.  
2) **c) 204** — No content expected on successful DELETE.  
3) **Netmiko** (CLI), **NAPALM** (validation/diffs). Others: HTTPX (APIs).  
4) **ifHCInOctets** are 64‑bit counters; less wrap at high speeds.  
5) Catch unintended changes; build safe blast radius and faster rollback.  
6) `import yaml, json; data = yaml.safe_load(open('inventory.yml'))`  
7) **Check mode**: `ansible-playbook play.yml --check --diff`  
8) Shows vendor‑normalized diffs before commit; enforces idempotence.  
9) **Retry with backoff**; honor `Retry-After` header; add jitter.  
10) `--limit r1,j1`  
11) **`rollback 1`** (or appropriate number), then validate.  
12) `code/capstone/artifacts/<timestamp>/<hostname>/`  
13) Examples: explicit allow‑list; concurrency caps; stop owner; pre‑checks; rollback plan.  
14) **SQLite** + **JSON** (or CSV); consistent schema enables reports.  
15) Set `expect_string` and `global_delay_factor`; ensure `secret` is provided.