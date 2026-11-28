# Required Assignment 15.1: DNS Detective Work

Student: Muralee Krishnan
Date: 2026-07-25
Environment: macOS terminal using `dig`


## 1) Command Outputs and Explanations

### Part 1A: A Records (Basic Name-to-IP Mapping)

Command:
```bash
dig google.com A +short
```
Output:
```text
172.253.118.102
172.253.118.113
172.253.118.139
172.253.118.100
172.253.118.101
172.253.118.138
```
These are IPv4 addresses returned for `google.com`. Multiple A records show that the domain can resolve to different backend servers, which supports load distribution and resilience. If one endpoint becomes unavailable, traffic can still be sent to others.

Command:
```bash
dig nus.edu.sg A +short
```
Output:
```text
45.60.35.225
45.60.33.225
```
`nus.edu.sg` also returns multiple A records, indicating more than one reachable edge or origin path. This helps improve availability and can reduce latency through traffic steering. The DNS mechanism is the same as for global tech domains, but the infrastructure behind each domain differs.

### Part 1B: CNAME Records (Aliases)

Command:
```bash
dig www.github.com CNAME +short
```
Output:
```text
github.com.
```
Explanation :
This shows `www.github.com` is an alias of `github.com`. CNAME records let organisations keep user-friendly hostnames while retaining flexibility to repoint services without changing client behavior. It also simplifies DNS management for multiple entry points.

Command:
```bash
dig www.microsoft.com CNAME
```
Output:
```text
; <<>> DiG 9.10.6 <<>> www.microsoft.com CNAME
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 50818
;; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 512
;; QUESTION SECTION:
;www.microsoft.com.             IN      CNAME

;; ANSWER SECTION:
www.microsoft.com.      864     IN      CNAME   www.microsoft.com-c-3.edgekey.net.

;; Query time: 2 msec
;; SERVER: 192.168.0.1#53(192.168.0.1)
;; WHEN: Sat Jul 25 09:32:19 +08 2026
;; MSG SIZE  rcvd: 93
```

The response maps Microsoft’s web hostname to an edge-oriented alias under `edgekey.net`. This pattern is common when organisations use CDN or edge acceleration platforms. By changing the target of the alias, operators can reroute traffic quickly without asking users to change URLs.

### Part 1C: MX Records (Mail Infrastructure)

Command:
```bash
dig nus.edu.sg MX +short
```
Output:
```text
10 nus.in.tmes.trendmicro.com.
```

This MX record indicates NUS mail delivery is handled by infrastructure associated with Trend Micro. The value `10` is the MX preference, where lower values are higher priority. Outsourcing mail security/routing to specialist providers is a common enterprise pattern.

Command:
```bash
dig spotify.com MX +short
```
Output:
```text
5 alt2.aspmx.l.google.com.
10 aspmx2.googlemail.com.
10 aspmx3.googlemail.com.
10 aspmx4.googlemail.com.
10 aspmx5.googlemail.com.
1 aspmx.l.google.com.
5 alt1.aspmx.l.google.com.
```

Spotify has multiple MX records with different priorities, mostly pointing to Google mail infrastructure. This demonstrates redundancy and failover for inbound email. If one server path fails, other MX targets can continue receiving mail.

## 2) Part 2: DNS Detective Work on Real Organisations

### Part 2A: University Infrastructure Analysis

Command:
```bash
dig stanford.edu MX +short
```
Output:
```text
10 mxb-00000d07.gslb.pphosted.com.
10 mxa-00000d07.gslb.pphosted.com.
```
Explanation:
Stanford’s MX records show multiple equally preferred mail endpoints, suggesting active redundancy. The `pphosted.com` naming hints at outsourced or managed mail protection/gateway services. This supports resilience in university communication systems.

Command:
```bash
dig mit.edu TXT +short
```
Output:
```text
"airtable-verification=4283ac2aa983e97636807d478d6bf30c"
"e2ma-verification=xiiib"
"openai-domain-verification=dv-pavuNIk1XG88x99BoqSFI0Zs"
"mgverify=2a07014ab707abf9b6f984210c05ef7a1fd905296aebe173776844c14db61c1e"
"87EDC6C34B18248C3196DDDF99E346F0"
"v=spf1 include:mail.mythoshq.com ~all"
"atlassian-domain-verification=maRNLIMivtdhvCr9JoVuLKHWRn7mZOY8072lyRNeyamz0NHc/s0b0m3R3yt1NKK3"
"E2MA-VERIFICATION=8AWBB"
"atlassian-domain-verification=3Ex0JUvwojvbDLOJvNHnYUFEZCF+kwii0OjHbhDkymB97xpCOkkIFUoET2RQy15E"
"airtable-manual-domain-verification=ce83c94e-0127-4fd3-9265-3b37a46a7b8a"
"jamf-site-verification=Zb92YEBOKGMV1yFAEtYd1w"
"AIRTABLE-VERIFICATION=C8040E640F7DEAB69A01D68C91893E07"
"include:4920340.spf07.hubspotemail.net"
"google-site-verification=b4-1loZHD1WzNmews_hsTTKL__gLblD6iKBFbA4j97c"
"airtable-verification=46ae122907d40a1413b6a05898774435"
"v=spf1 include:_s00430413.autospf.email -all"
"ecgkc7fnflsm01hh6uqjr86h02"
"adobe-idp-site-verification=0817e32603f0dda03188b9f1f3bbaf4f754c5322926036af8890df7bf65cb90d"
"E2MA-VERIFICATION=86JGB"
"6B22D05A50CCFD8AEDE263D10A43B5F2"
"anthropic-domain-verification-4zkzdh=QhN4rrjaqMvpem4OLpNCpsSJP"
"atlassian-domain-verification=3eRva0Gy/EjVyKEw46uExfEXpDGJfhwocwVCy5NTxcPpf89AqdK3Lkc2Ert/Mram"
"google-site-verification=qNAffaSjUkhb2JCBb1BQ2nXAkcNYLeLc7G6vjMRD1js"
"google-site-verification=6ethhhET4cfz7L1Dfve9bCOTAqMr6IU79Va6gb8HxlA"
"1VNZ334aKc8FypCKDhIMOQBsKFd8gCgTFQuPlDwQfzPNxPCKonTOnhuFQ8+kE32E2TgkBiOp9EFab5nfVc+38g=="
"*fastly-domain-delegation-hnb9joooe7gojgqu4eth-00494769-2025-08-23"
"mandrill_verify.28vVgPhRZLda1o_v90CPWg"
"amazonses:asyYfDTQj+TCy9t5jFbakgwGbomDqXREEs3KdC0iMQE="
"e2ma-verification=xlabb"
"E2MA-VERIFICATION=C8D4"
"E2MA-VERIFICATION=MONGB"
"stripe-verification=fe726543b783764b2ba9137f4e675faa0709416ac7a5d9f50e21248a706ad93d"
"pardot_310211_*=a4e9728d1b90355b6240f4d7778cc4da11c10a20552ae99e6ed03d8e48c06583"
"google-site-verification=pqf9o422iIeT7mzfZmQwkpLYH3VTlB05OC9c_OncFOg"
"e2ma-verification=oiiib"
"e2ma-verification=uviib"
"e2ma-verification=piiib"
```
Explanation :
MIT’s TXT records show many third-party platform integrations and verification records, plus SPF-related entries. This indicates modern university IT environments are multi-provider and service-composed. DNS TXT becomes a practical map of organisational tooling and trust relationships.

Command:
```bash
dig cambridge.ac.uk A +short
```
Output:
```text
131.111.150.22
```
Explanation:
A single returned address can mean either a stable primary endpoint or that traffic distribution is happening at another DNS layer/edge alias not exposed by this direct query. Even simple A records are useful for identifying where web ingress begins. Compared with multi-A domains, this appears operationally simpler at first glance.

### Part 2B: Corporate Infrastructure Patterns

Command:
```bash
dig tesla.com A +short
```
Output:
```text
23.7.244.207
2.18.48.207
2.18.51.207
2.18.54.207
2.18.53.207
2.18.55.207
23.40.100.207
2.18.50.207
2.18.49.207
2.18.52.207
```

Command:
```bash
dig tesla.com MX +short
```
Output:
```text
10 tesla-com.mail.protection.outlook.com.
```

Command:
```bash
dig tesla.com TXT +short
```
Output:
```text
"cursor-domain-verification-6kgt2s=sxbxrRmk2tNjItWtmh1swmBM0"
"bugcrowd-verification=40bd5dd89a6e4073ca9bc76feac3a47b"
"_f32sd18rpksw3zh1hgbhaulpv016hoh"
"_i88zzpi9e3jr0xglot953efk0ui36y5"
"dell-technologies-domain-verification=tesla.com_c363f56d-9650-430a-82d3-04ac2257c64a_1756487968"
"T0E0S29854"
"google-site-verification=Xg2DEUg2oCz1q9RMx8gh2htHK16_GG9cZXY_eyeSf6w"
"adobe-sign-verification=efb2da198047b7a154bd604d2721038b"
"_w19nckjurfa4aldim48vtbrxsq1phnv"
"adobe-idp-site-verification=321c026a-3a8c-4206-a1fa-391a59585c54"
"apple-domain-verification=C9J7eOtEbm7Dqr88"
"jamf-site-verification=u4x3LuqSfpoLn5nJ0zMd5g"
"logmein-domain-confirmation=9zxwVn2buGWrLtU24J88"
"zapier-domain-verification-challenge=64e810e8-0fe1-4de0-b104-229592811c5b"
"logmein-verification-code=JFAnsPovogeJ4IeW5MXCU3r0C"
"domain-verification=0f075f7f33bd0e577c0a56c5bb071f9eedadba45f32da11304913c6afd4b99c7"
"apple-domain-verification=CHZ8RLPKu4dlRxlaNa_nR9oA2MjZ1n2fiE9s0QlbRO8"
"_quuerjb9mywulmdygnzgnt9awyzm15c"
"onetrust-domain-verification=480735b10e124e23916192d7e4321902"
"SFMC-qkAv7SvlQaslp7NEALX8t68s_AZWOQB6ThKQS5l5"
"ms-domain-verification=e335cec9-0ff5-4a54-b8bc-8966a8d146db"
"google-site-verification=Y7lbse5bSatjXaqSBOWXjsit4mOp9cQzfLDpnQUSZlg"
"onetrust-domain-verification=79a1328740f44bc48dd97ab52c0c3377"
"atlassian-domain-verification=U31RjXDO5NBJROoOVpVEsKJ7daGpXuXPDF8HeqlmvXUKOtTao652TOMtejHrohKB"
"ms-domain-verification=820e4be7-563e-4f52-b73a-5c9ecdd2fda4"
"cloudflare_dashboard_sso=5c0b681b716d2de0666f5a564a4d9c0d"
"v=spf1 ip4:54.240.84.225/32 ip4:54.240.84.226/31 ip4:54.240.84.228/30 ip4:54.240.84.232/29 ip4:54.240.84.240/29 ip4:54.240.84.248/30 ip4:54.240.84.252/32 ip4:44.239.249.139 ip4:52.24.70.112 ip4:34.223.204.78 ip4:213.244.145.203 ip4:213.244.145.219 ip4:213"
".244.145.204 ip4:213.244.145.220 ip4:8.47.24.203 ip4:8.47.24.219 ip4:8.47.24.204 ip4:8.47.24.220 ip4:8.45.124.203 ip4:8.45.124.219 ip4:8.45.124.204 ip4:8.45.124.220 ip4:8.21.14.203 ip4:8.21.14.219 ip4:8.21.14.204 ip4:8.21"
".14.220 ip4:8.21.14.194 ip4:8.21.14.211 ip4:212.49.145.0/24 ip4:91.103.52.0/22 ip4:168.245.123.10 ip4:216.81.144.165 ip4:149.72.247.52 ip4:149.72.134.64 ip4:149.72.152.236 ip4:149.72.163.58 ip4:149.72.172.170 ip4:167.89.90.62 ip4:158.228"
".129.79 ip4:216.81.144.165 ip4:117.50.14.178 ip4:117.50.35.199 ip4:54.240.42.110 ip4:54.240.42.111 ip4:199.71.239.178 ip4:67.216.183.10 ip4:8.43.178.222 ip4:64.95.144.196 ip4:199.71.239.52 include:u13494342.wl093.sendgrid.net include:spf.protection.outlook.com include:mail.zendesk.com include:_spfsn.teslam"
"otors.com include:_spf.qualtrics.com include:_spf.ultipro.com include:_spf.psm.knowbe4.com include:spf1.sendcloud.org include:spf2.sendcloud.org -all"
"MS=ms22358213"
"atlassian-domain-verification=FuJL8qfcWp7BKpnaomRV1Vmay09Vt0rdhikq9Gh/CwPYjsvTIwkrhaVAX1idqUMl"
"traction-guest=b4f7ad59-bf17-4b3c-8b36-9c2d28f1de32"
"55zNJIDU0xk94IfGJtL+Hh+wje5JzOS6GY+ntggZF908AUsx0LBKgr+Nln3CgZEUifxSuN09M05jYpdbd6+cpw=="
"docker-verification=74d1ec4e-a7a6-48a7-9568-9bd0faac833f"
"google-site-verification=f1YoSQ3nrxPHwlfkwT9Mj_7M_rzQ2RqCPBYHJ9CQNlY  "
"teamviewer-sso-verification=2fc989f75b19494fab5eb0e2c22dd625"
```
Explanation:
Tesla returns many A records, which strongly suggests globally distributed front-end capacity and DNS-driven load distribution. MX points to Microsoft 365 (`mail.protection.outlook.com`), indicating managed enterprise mail security. TXT records show extensive verification/security integrations and a detailed SPF policy, reflecting a complex multi-service enterprise architecture.

### Part 2C: CDN Detection

Command:
```bash
dig cnn.com A +short
```
Output:
```text
151.101.67.5
151.101.131.5
151.101.195.5
151.101.3.5
```

Command:
```bash
dig media.cnn.com A +short
```
Output:
```text
cnn-tls.map.fastly.net.
199.232.47.5
```

`media.cnn.com` resolves via an alias containing `fastly.net`, while `cnn.com` resolves to a different IP set. This split is a classic pattern where media/static delivery is offloaded to CDN infrastructure, while the main domain may follow separate routing policies. The result demonstrates DNS-based traffic steering for content performance.

## 3) Part 3: Service Discovery in Action

### Part 3A: Subdomain Exploration

Command:
```bash
dig api.github.com A +short
```
Output:
```text
20.205.243.168
```

Command:
```bash
dig mail.google.com A +short
```
Output:
```text
172.217.194.19
172.217.194.17
172.217.194.18
172.217.194.83
```

Command:
```bash
dig blog.cloudflare.com A +short
```
Output:
```text
104.18.28.7
104.18.29.7
```

Different subdomains map to different infrastructures, proving service decomposition by function (API, mail, blog/content). This separation supports independent scaling, security policy boundaries, and operational ownership. DNS naming is therefore a practical service discovery interface for distributed systems.

### Part 3B: Geographic Distribution

Command:
```bash
dig amazon.com A +short
```
Output (run 1):
```text
98.87.170.71
98.87.170.74
98.82.161.185
```
Output (run 2):
```text
98.87.170.71
98.82.161.185
98.87.170.74
```
Output (run 3):
```text
98.87.170.71
98.82.161.185
98.87.170.74
```

The same three addresses were returned across runs, with minor ordering differences. This still reflects multi-endpoint routing and high-availability design. In other networks or geographies, the returned set may differ more significantly, showing location-aware DNS response behavior.

## 4) Observations Summary

### DNS record types
A records provided endpoint addresses and often multiple targets for resilience. CNAME records showed alias layering that enables flexible infrastructure changes. MX records revealed real mail providers and priority-based failover. TXT records exposed verification/security metadata and SPF sender policy configuration.

### Service discovery
Subdomain lookups (`api`, `mail`, `blog`) demonstrated that organisations partition services by hostname and often by infrastructure. DNS acts as the first discovery mechanism clients use to find the right backend service.

### CDN usage
`media.cnn.com` showing a Fastly-linked alias is direct evidence of CDN-enabled media delivery. Distinct DNS paths between core domain and media domain reflect performance optimization and traffic specialization.

### Geographic routing
Large domains (`google.com`, `tesla.com`, `amazon.com`) returned multiple addresses, consistent with distributed edge/front-door architectures. Geographic routing can be subtle in one location and more obvious across different networks.

## 5) Final Reflection
DNS is a foundational control plane for distributed systems, not just a phone book from name to IP. In this activity, A and CNAME records showed how organisations abstract service endpoints so they can shift traffic, add capacity, and recover from failures without changing user-facing URLs. MX and TXT records revealed operational dependencies that are usually invisible to end users: managed mail gateways, SPF anti-spoofing policies, and many third-party verification tokens that bind security and SaaS workflows to a domain. These records together illustrate how modern systems are assembled from multiple providers while remaining reachable through a coherent namespace.

From a scalability perspective, DNS enables horizontal growth by returning multiple addresses and steering clients toward distributed infrastructure. From a reliability perspective, DNS supports redundancy (multiple records), failover ordering (MX priority), and fast reconfiguration through alias updates. From a performance perspective, CDN-oriented aliasing helps route content requests to optimized delivery paths. As a DevOps capability, DNS literacy is essential because it exposes architecture, dependencies, and resilience mechanisms in a way that is both testable and actionable during troubleshooting and change planning.

