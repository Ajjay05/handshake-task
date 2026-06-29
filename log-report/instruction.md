There is an Apache-style access log located at `/app/access.log`. Write a script that parses this log file and generates a JSON summary report.

Your report must be written to `/app/report.json` with the following structure:
1. `total_requests`: The total number of requests in the log file (integer).
2. `unique_ips`: The number of unique client IP addresses (integer).
3. `top_path`: The most frequently requested path (string).

Success criteria:
1. The report file exists at `/app/report.json`.
2. The report file is valid JSON containing a single dictionary object.
3. The `total_requests` key has the correct count of total requests.
4. The `unique_ips` key has the correct count of unique client IP addresses.
5. The `top_path` key has the correct most popular path string.
