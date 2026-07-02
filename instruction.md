There is an Apache-style access log at /app/access.log. Each line has the common log format: client IP first, then identity, user, timestamp in brackets, the quoted request line ("METHOD /path HTTP/1.1"), status code, and response size. Blank lines may appear and must be ignored.

Analyze the log and write a JSON summary report to /app/report.json. The report must be a single JSON object with exactly these three keys:

- "total_requests": integer, the number of non-empty log lines
- "unique_ips": integer, the number of distinct client IP addresses
- "top_path": string, the request path that appears most often in the log

Success criteria:

1. /app/report.json exists and parses as a JSON object.
2. "total_requests" equals the number of non-empty lines in /app/access.log.
3. "unique_ips" equals the number of distinct client IPs in /app/access.log.
4. "top_path" equals the most frequently requested path in /app/access.log.
