# Implementation Guide & Supporting Commands
## Assignment 14.1 - Elastic Stack Logging Pipeline

---

## STEP 1: Data Collection & Shipping (Filebeat) - Actual Commands Used

### 1.1 Create Test Nginx Log Directory and File

```bash
# Create the log directory
sudo mkdir -p /var/log/nginx

# Create test Nginx access log with sample data
sudo tee /var/log/nginx/access.log << 'EOF'
192.0.2.123 - johndoe [18/Jul/2026:14:32:15 +0000] "GET /api/users HTTP/1.1" 200 5234 "-" "Mozilla/5.0"
192.0.2.124 - alice [18/Jul/2026:14:32:16 +0000] "POST /api/login HTTP/1.1" 401 1024 "-" "curl/7.68"
192.0.2.125 - bob [18/Jul/2026:14:32:17 +0000] "GET /api/data HTTP/1.1" 500 512 "-" "Firefox"
192.0.2.126 - charlie [18/Jul/2026:14:32:18 +0000] "DELETE /api/users/123 HTTP/1.1" 403 256 "-" "Safari"
EOF

# Verify the file was created
cat /var/log/nginx/access.log
```

**Expected Output:**
```
192.0.2.123 - johndoe [18/Jul/2026:14:32:15 +0000] "GET /api/users HTTP/1.1" 200 5234 "-" "Mozilla/5.0"
192.0.2.124 - alice [18/Jul/2026:14:32:16 +0000] "POST /api/login HTTP/1.1" 401 1024 "-" "curl/7.68"
192.0.2.125 - bob [18/Jul/2026:14:32:17 +0000] "GET /api/data HTTP/1.1" 500 512 "-" "Firefox"
192.0.2.126 - charlie [18/Jul/2026:14:32:18 +0000] "DELETE /api/users/123 HTTP/1.1" 403 256 "-" "Safari"
```

### 1.2 Run Filebeat in Docker

**Command:**
```bash
docker run -d \
  --name filebeat \
  --network module14_elastic \
  -v /var/log/nginx/access.log:/var/log/nginx/access.log:ro \
  -v /Volumes/tech/python-projects/NUS-DEvOps_Course/module14/filebeat.yml:/usr/share/filebeat/filebeat.yml:ro \
  docker.elastic.co/beats/filebeat:8.9.0 \
  filebeat -e -strict.perms=false
```

**What this does:**
- `-d` → Run in background (detached)
- `--name filebeat` → Container name for easy reference
- `--network module14_elastic` → Connect to Docker Compose network (same as Elasticsearch/Logstash)
- `-v /var/log/nginx/access.log:/var/log/nginx/access.log:ro` → Mount log file (read-only)
- `-v .../filebeat.yml:/usr/share/filebeat/filebeat.yml:ro` → Mount configuration (read-only)
- `docker.elastic.co/beats/filebeat:8.9.0` → Official Elastic Filebeat image
- `filebeat -e -strict.perms=false` → Run Filebeat with relaxed permissions

**Expected Output:**
```
Status: Downloaded newer image for docker.elastic.co/beats/filebeat:8.9.0
3cdabb91530ada2be62c3f1c508784681dc85f5a51fb3eed3ec72b4b44fc8d17
```

### 1.3 Verify Filebeat is Running

```bash
# Check if container is running
docker ps | grep filebeat

# Expected output:
# 3cdabb9...   docker.elastic.co/beats/filebeat:8.9.0   ...   Up X seconds   filebeat
```

### 1.4 Check Filebeat Logs

```bash
# View last 30 lines of logs
docker logs filebeat | tail -30

# Expected output (should show harvesting started):
# INFO    input/log/harvester.go:298    Harvesting started for file: /var/log/nginx/access.log
# INFO    [publisher]    Connection to Logstash established
```

### 1.5 filebeat.yml Configuration Explained

**File Location:** `/Volumes/tech/python-projects/NUS-DEvOps_Course/module14/filebeat.yml`

**Key Sections:**

**Input Configuration:**
```yaml
filebeat.inputs:
- type: log
  enabled: true
  paths:
    - /var/log/nginx/access.log
```
- Monitors `/var/log/nginx/access.log` for new log entries
- Type: `log` means file-based input

**Metadata Enrichment:**
```yaml
  fields:
    environment: production
  fields_under_root: true
```
- Adds `environment: production` to every log event
- `fields_under_root: true` places it at JSON root level (not nested)

**Output Configuration:**
```yaml
output.logstash:
  hosts: ["localhost:5044"]
  ssl.enabled: false
```
- Sends logs to Logstash on port 5044
- SSL disabled for development (enable for production)

### 1.6 Data Flow at This Stage

```
/var/log/nginx/access.log
    ↓
Filebeat reads new log lines (harvesting)
    ↓
Enriches with: environment: production
    ↓
Batches events (~128 per batch)
    ↓
Sends to Logstash on localhost:5044
    ↓
Waits for acknowledgement from Logstash
    ↓
Marks as sent, continues reading
```

### 1.7 Troubleshooting Step 1

**Issue: Permission denied when creating /var/log/nginx**
```bash
# Solution: Use sudo
sudo mkdir -p /var/log/nginx
```

**Issue: File redirection fails with sudo**
```bash
# Wrong way:
sudo cat > /var/log/nginx/access.log << 'EOF'  # ✗ Fails

# Correct way:
sudo tee /var/log/nginx/access.log << 'EOF'   # ✓ Works
```

**Issue: Filebeat not connecting to Logstash**
```bash
# Check if Docker container is on correct network
docker inspect filebeat | grep -A 5 "Networks"

# Check Logstash is listening on port 5044
docker exec logstash netstat -tlnp | grep 5044
```

**Issue: Filebeat container exiting immediately**
```bash
# View full error logs
docker logs filebeat --tail 50

# If config file error, validate:
filebeat test config -c /Volumes/tech/python-projects/NUS-DEvOps_Course/module14/filebeat.yml
```

---

## Quick Start Commands

### 1. Validate All Configurations

```bash
#!/bin/bash
# Validation script - save as validate_stack.sh

echo "=== Validating Filebeat Configuration ==="
filebeat test config -c filebeat.yml
if [ $? -eq 0 ]; then echo "✓ Filebeat config valid"; fi

echo -e "\n=== Validating Logstash Configuration ==="
logstash -f logstash.conf --config.test_and_exit
if [ $? -eq 0 ]; then echo "✓ Logstash config valid"; fi

echo -e "\n=== Checking Elasticsearch Connection ==="
curl -s http://localhost:9200/ | jq -r '.version.number' | grep -q . && echo "✓ Elasticsearch running"

echo -e "\n=== Configuration Validation Complete ==="
```

### 2. Deploy ILM Policy and Template

```bash
#!/bin/bash
# Setup script - save as setup_ilm.sh

ELASTICSEARCH_URL="http://localhost:9200"

echo "=== Registering ILM Policy ==="
curl -X PUT "$ELASTICSEARCH_URL/_ilm/policy/log-lifecycle-policy" \
  -H 'Content-Type: application/json' \
  -d @ilm_policy.json

echo -e "\n=== Registering Index Template ==="
curl -X PUT "$ELASTICSEARCH_URL/_index_template/production-logs-template" \
  -H 'Content-Type: application/json' \
  -d @tie-to-index.json

echo -e "\n=== Verifying ILM Policy ==="
curl -s "$ELASTICSEARCH_URL/_ilm/policy/log-lifecycle-policy" | jq '.policies.log-lifecycle-policy.phases'

echo -e "\n=== Verifying Index Template ==="
curl -s "$ELASTICSEARCH_URL/_index_template/production-logs-template" | jq '.index_templates[0].template.settings'
```

### 3. Setup RBAC

```bash
#!/bin/bash
# RBAC script - save as setup_rbac.sh

ELASTICSEARCH_URL="http://localhost:9200"

echo "=== Creating Frontend Developer Role ==="
curl -X POST "$ELASTICSEARCH_URL/_security/role/frontend-developer-role" \
  -H 'Content-Type: application/json' \
  -d @rbac_role.json

echo -e "\n=== Creating Frontend Developer User ==="
curl -X POST "$ELASTICSEARCH_URL/_security/user/frontend_dev" \
  -H 'Content-Type: application/json' \
  -d '{
    "password": "SecurePassword123!",
    "roles": ["frontend-developer-role"],
    "full_name": "Frontend Developer",
    "email": "dev@example.com"
  }'

echo -e "\n=== Verifying Role ==="
curl -s "$ELASTICSEARCH_URL/_security/role/frontend-developer-role" | jq '.roles.frontend-developer-role'
```

---

## Grok Pattern Explanation

### Standard Nginx Access Log Format

**Raw Log Example:**
```
192.0.2.123 - johndoe [18/Jul/2026:14:32:15 +0000] "GET /api/users HTTP/1.1" 200 5234 "-" "Mozilla/5.0"
```

### Grok Pattern Breakdown

```grok
%{IPORHOST:clientip}      # IP address or hostname of client
%{DATA:ident}             # IDENT RFC 1413 identity (usually -)
%{DATA:auth}              # HTTP authentication username (usually - or actual user)
\[%{HTTPDATE:timestamp}\] # HTTP date format in brackets
"%{WORD:method}           # HTTP method (GET, POST, PUT, DELETE, etc.)
%{DATA:request}           # Requested URI/path
HTTP/%{NUMBER:http_version}" # HTTP version
%{NUMBER:status}          # HTTP response status code
%{NUMBER:bytes}           # Response size in bytes
"%{DATA:referrer}"        # HTTP Referer header
"%{DATA:useragent}"       # User-Agent header
```

### Mapping to Elasticsearch Fields

| Grok Field | ES Type | Purpose | Query Example |
|------------|---------|---------|----------------|
| clientip | ip | Source IP address | `clientip: 192.0.2.0/24` |
| ident | keyword | IDENT value | `ident: "-"` |
| auth | keyword | Authenticated user | `auth: johndoe` |
| timestamp | keyword | Log timestamp | `timestamp: "18/Jul/2026:14:32:15"` |
| method | keyword | HTTP verb | `method: (GET OR POST)` |
| request | text | URI path | `request: /api/users` |
| http_version | float | Protocol version | `http_version: 1.1` |
| status | integer | Response code | `status: [500 TO 599]` (5xx errors) |
| bytes | integer | Response size | `bytes: [>1000000]` (>1MB) |
| referrer | text | Previous page | `referrer: example.com` |
| useragent | text | Client browser | `useragent: Mozilla` |

---

## GeoIP Enrichment Details

### GeoIP Filter Configuration

```conf
geoip {
  source => "clientip"           # Input field (extracted IP)
  target => "geoip"              # Output field name
  database => "/usr/share/GeoIP/GeoLite2-City.mmdb"
}
```

### GeoIP Output Structure

```json
{
  "geoip": {
    "ip": "192.0.2.123",
    "country_code2": "SG",
    "country_code3": "SGP",
    "country_name": "Singapore",
    "continent_code": "AS",
    "region_name": "Singapore",
    "city_name": "Singapore",
    "timezone": "Asia/Singapore",
    "latitude": 1.3521,
    "longitude": 103.8198,
    "location": {
      "lat": 1.3521,
      "lon": 103.8198
    }
  }
}
```

### Kibana Visualisation Using GeoIP

**For Coordinate Map:**
```
Aggregation: Terms on geoip.country_name
Size: 50
Order: Descending by doc_count
```

**For Drill-Down Analysis:**
```
Query: geoip.country_name: "Singapore"
Sub-aggregation: geoip.city_name
```

---

## ILM Policy Phase Transitions

### Timeline Example

```
Day 0:   Index created (e.g., production-webapp-logs-2026.07.18)
         ↓
         HOT PHASE (Active writes & searches)
         • Priority: 100
         • High refresh rate
         • Full replicas
         ↓
Day 7:   Rollover triggered OR max_age reached
         ↓
         WARM PHASE (Read-only, reduced replicas)
         • Priority: 50
         • No new data
         • Read-only enabled
         • Single replica
         ↓
Day 30:  Optional COLD PHASE
         • Priority: 0
         • Searchable snapshot (optional)
         ↓
Day 90:  DELETE PHASE (Automatic deletion)
         • Indices removed
         • Storage freed
```

### Checking Phase Status

```bash
# View all indices and their lifecycle status
curl -s http://localhost:9200/_ilm/status | jq

# Check specific index phase
curl -s http://localhost:9200/production-webapp-logs-2026.07.18/_ilm/explain | jq '.indices."production-webapp-logs-2026.07.18"'

# Common fields in response:
# - phase: current phase (hot/warm/cold/delete)
# - phase_time: timestamp when phase started
# - action: current action being executed
# - action_time: timestamp when action started
# - step: current step within action
# - step_time: timestamp when step started
# - is_managed_by_ilm: true/false
```

---

## Index Template Field Mappings

### Why Proper Mapping Matters

**Without explicit mapping:**
- Text fields analyzed tokenized (loses exact values)
- Numeric strings stored as text (slow aggregations)
- GeoIP data not properly indexed for geo-queries

**With explicit mapping:**
- Keywords kept intact for exact matching and aggregations
- Numerics properly indexed for range queries
- GeoIP geo_point type enables coordinate mapping

### Critical Mappings in Template

```json
"status": {
  "type": "integer"          // Enables range queries: status >= 500
}

"clientip": {
  "type": "ip"               // Enables CIDR queries: 192.0.2.0/24
}

"geoip.location": {
  "type": "geo_point"        // Enables geo-distance queries
}

"request": {
  "type": "text",
  "fields": {
    "keyword": {
      "type": "keyword"      // Enables exact matching and aggregations
    }
  }
}
```

---

## RBAC Role Details

### Why Read-Only Access?

1. **Principle of Least Privilege**: Users get only required permissions
2. **Audit Trail**: Elasticsearch logs all actions; read-only prevents accidental changes
3. **Compliance**: Many regulations require read-only data access for operational roles
4. **Risk Mitigation**: Prevents accidental index deletion or data corruption

### Permission Breakdown

| Privilege | Allows | Denies |
|-----------|--------|--------|
| read | Search queries, GET requests | Write, delete, mapping changes |
| view_index_metadata | View index settings, mappings | Modify settings or mappings |
| search | Use search API | Use mget or bulk APIs |

### Kibana Feature Permissions

```json
"applications": [
  {
    "application": "kibana-.kibana",
    "privileges": [
      "feature_discover.read",      // View Discover app (search)
      "feature_visualize.read",     // View saved visualizations
      "feature_dashboard.read",     // View saved dashboards
      "feature_dev_tools.read",     // View Dev Tools Console
      "ui_search",                  // UI element: search
      "ui_dashboard_view",          // UI element: dashboard view
      "ui_visualize_view"           // UI element: visualization view
    ],
    "resources": ["*"]              // Apply to all spaces
  }
]
```

### Testing Role Permissions

```bash
# User created: frontend_dev with role frontend-developer-role
# Password: SecurePassword123!

# ✓ This should SUCCEED (read allowed)
curl -u frontend_dev:SecurePassword123! \
  http://localhost:9200/production-webapp-logs-2026.07.18/_search

# ✗ This should FAIL (write denied)
curl -u frontend_dev:SecurePassword123! -X PUT \
  http://localhost:9200/production-webapp-logs-2026.07.18/_settings \
  -H 'Content-Type: application/json' \
  -d '{"number_of_replicas": 2}'

# ✗ This should FAIL (delete denied)
curl -u frontend_dev:SecurePassword123! -X DELETE \
  http://localhost:9200/production-webapp-logs-2026.07.18

# ✗ This should FAIL (cross-index access denied)
curl -u frontend_dev:SecurePassword123! \
  http://localhost:9200/.security/_search
```

---

## Kibana Dashboard Configuration

### Dashboard Layout

```
┌─────────────────────────────────────────┬──────────────────────┐
│                                         │                      │
│  Request Volume Line Chart              │  Error Rate Gauge    │
│  (24x15 grid units)                     │  (12x15 grid units)  │
│                                         │                      │
├─────────────────────────────────────────┼──────────────────────┤
│                                         │                      │
│  Geographic Distribution Map            │  Slowest Endpoints   │
│  (24x15 grid units)                     │  Table (12x15)       │
│                                         │                      │
└─────────────────────────────────────────┴──────────────────────┘
```

### Visualisation Data Queries

**1. Request Volume (Line Chart)**
```
Query: match_all
Aggregation: 
  - Metric: Count
  - Bucket: Date histogram (@timestamp, auto-interval)
```

**2. Error Rate (Gauge)**
```
Query: match_all
Aggregation:
  - Metric: Count (total requests)
  - Bucket: Filter status:[500 TO 599] (5xx only)
Calculation: (5xx_count / total_count) × 100
```

**3. Geographic Distribution (Region Map)**
```
Query: exists geoip.country_name
Aggregation:
  - Metric: Count
  - Bucket: Terms on geoip.country_name, size 50
```

**4. Slowest Endpoints (Data Table)**
```
Query: match_all
Aggregation:
  - Metric: Average of bytes (response size proxy)
  - Bucket 1: Terms on request, size 5
  - Bucket 2: Terms on method, size 1
Sort: Descending by average response size
```

---

## Performance Tuning

### For Development/Testing

- Single shard, single replica: Faster index creation, lower resource usage
- ILM minimum phases shortened: Faster testing of lifecycle transitions
- Minimal Logstash workers: Acceptable for low volume

### For Production

```bash
# Scale up for high volume
# Elasticsearch:
"index.number_of_shards": 3        # Distribute across nodes
"index.number_of_replicas": 2      # Redundancy

# Logstash:
"pipeline.workers": 8              # Match CPU cores
"pipeline.batch.size": 1000        # Larger batches, higher throughput

# Filebeat:
"filebeat.spool_size": 2048        # Buffer size in KB
```

---

## Troubleshooting Decision Tree

```
Logs not appearing in Elasticsearch?
├─ Check Filebeat running: systemctl status filebeat
├─ Check Filebeat config: filebeat test config
├─ Check Logstash running: systemctl status logstash
├─ Check Logstash config: logstash --config.test_and_exit
├─ Check connectivity: nc -zv localhost 5044
└─ Check logs: tail -f /var/log/filebeat/filebeat.log

Logs appearing but not parsed correctly?
├─ Check Grok pattern: https://grokdebug.herokuapp.com/
├─ Search for failures: curl http://localhost:9200/production-webapp-logs-*/_search?q=tags:grok_parse_failure
├─ Check log format: cat /var/log/nginx/access.log | head -1
└─ Verify Grok regex matches: grep pattern logstash.conf

Indices not transitioning through ILM?
├─ Check policy: curl http://localhost:9200/_ilm/policy/log-lifecycle-policy
├─ Check index status: curl http://localhost:9200/production-webapp-logs-*/_ilm/explain
├─ Check ILM cluster task: curl http://localhost:9200/_ilm/stats
└─ Check cluster nodes: curl http://localhost:9200/_nodes/info
```

---

## Security Checklist

- [ ] Elasticsearch security enabled in elasticsearch.yml
- [ ] TLS certificates generated for all components
- [ ] Firewall rules restrict 9200, 5044, 5601 to trusted IPs
- [ ] Passwords meet complexity requirements (>12 chars, mixed case, numbers, special)
- [ ] RBAC role follows principle of least privilege
- [ ] Audit logging enabled for sensitive operations
- [ ] Regular backups configured via Elasticsearch snapshots
- [ ] Log rotation configured (Filebeat, Logstash)
- [ ] GeoIP database permissions restricted (read-only for logstash user)

---

## Cleanup & Rollback

### Remove ILM Policy and Indices

```bash
# WARNING: This deletes data!

# Remove indices matching pattern
curl -X DELETE "http://localhost:9200/production-webapp-logs-*"

# Remove ILM policy
curl -X DELETE "http://localhost:9200/_ilm/policy/log-lifecycle-policy"

# Remove index template
curl -X DELETE "http://localhost:9200/_index_template/production-logs-template"

# Remove RBAC role
curl -X DELETE "http://localhost:9200/_security/role/frontend-developer-role"

# Remove RBAC user
curl -X DELETE "http://localhost:9200/_security/user/frontend_dev"
```

---

## Version Compatibility

**Tested with:**
- Elasticsearch 8.0.0 - 8.9.0
- Logstash 8.0.0 - 8.9.0
- Filebeat 8.0.0 - 8.9.0
- Kibana 8.0.0 - 8.9.0

**Known Issues:**
- GeoIP database: Requires manual download of GeoLite2-City.mmdb
- TLS: Certificates must be generated and paths updated in configs
- Kibana: Dashboard import may require space adjustment

---

## References

- [Elasticsearch Documentation](https://www.elastic.co/guide/en/elasticsearch/reference/current/index.html)
- [Logstash Grok Reference](https://www.elastic.co/guide/en/logstash/current/plugins-filters-grok.html)
- [Filebeat Configuration](https://www.elastic.co/guide/en/beats/filebeat/current/configuring-howto-filebeat.html)
- [Index Lifecycle Management](https://www.elastic.co/guide/en/elasticsearch/reference/current/index-lifecycle-management.html)
- [RBAC Documentation](https://www.elastic.co/guide/en/elasticsearch/reference/current/authorization.html)

