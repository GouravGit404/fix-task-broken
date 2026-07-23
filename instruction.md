Please analyze the web server access log located at `/var/log/access.log` and generate a structured JSON report saved to `/app/report.json`.

Success Criteria:
1. Parse all log entries in `/var/log/access.log` and save the output JSON report to `/app/report.json`.
2. Include a top-level key `"total_requests"` containing the total integer count of log entries processed.
3. Include a top-level key `"status_codes"` mapping each HTTP status code (as string keys) to its total occurrence count (as integer values).
4. Include a top-level key `"top_endpoints"` listing the top 3 most requested URI paths as an array of strings sorted in descending order of request count.
