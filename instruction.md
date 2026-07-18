An Apache-style access log is at /app/access.log. Parse it and write a summary
report as JSON to /app/report.json.

The report must be a JSON object containing exactly these three keys:
- total_requests: an integer, the total number of request lines in the log.
- unique_ips: an integer, the count of distinct client IP addresses that appear in the log.
- top_path: a string, the single request path (e.g. "/index.html") that appears
  most often across all requests. If there is a tie, any of the tied paths is
  acceptable.

Your solution is complete when:
1. /app/report.json exists.
2. It contains valid JSON with exactly the three keys above, and no others.
3. total_requests equals the number of requests in /app/access.log.
4. unique_ips equals the number of distinct client IPs in /app/access.log.
5. top_path equals the most frequently requested path in /app/access.log.
