# HTTP Status Codes (NetOps Core)

- **200 OK** — GET succeeded.
- **201 Created** — Resource created (POST/PUT).
- **204 No Content** — Success without body (DELETE/PUT).
- **400 Bad Request** — Check payload/parameters.
- **401 Unauthorized** — Auth problem (token/creds).
- **403 Forbidden** — Lacks permission/role/ACL.
- **404 Not Found** — Wrong path/resource.
- **409 Conflict** — State mismatch; retry with PATCH/PUT.
- **429 Too Many Requests** — Backoff and retry.
- **5xx Server Errors** — Retry with exponential backoff.