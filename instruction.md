An Apache-style access log is available at `/app/access.log`.

Parse the log and write a JSON report to `/app/report.json` containing exactly these three fields:

- `total_requests` — integer, total number of log lines
- `unique_ips`     — integer, number of distinct client IP addresses
- `top_path`       — string, the request path that appears most often

Example output shape (values are illustrative):
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
