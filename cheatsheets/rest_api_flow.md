# REST API Flow (RESTCONF/Junos REST)

1) Auth (basic/token). Verify with a small GET (e.g., `/restconf/data/ietf-interfaces:interfaces`).
2) GET current state; filter fields if supported.
3) PUT (idempotent) or PATCH (merge) the desired state.
4) Validate with GET; compare to intended.
5) Handle pagination (Link headers or `next` tokens).
6) Retry/backoff on 429/5xx with jitter.