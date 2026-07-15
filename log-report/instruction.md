There is an Apache-style access log at `/app/access.log` in the working directory.

Parse the log and write a JSON summary report to `/app/report.json` with the
following fields:

- `total_requests` — the total number of request lines in the log.
- `unique_ips` — the number of distinct client IP addresses that made requests.
- `top_path` — the request path (e.g. `/index.html`) that appears most often
  across all requests. If multiple paths are tied for the highest count, any
  one of the tied paths is acceptable.

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object contains the keys `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` exactly matches the number of request lines in `/app/access.log`.
4. `unique_ips` exactly matches the number of distinct client IPs in `/app/access.log`.
5. `top_path` matches the actual most-frequently-requested path in `/app/access.log`.
