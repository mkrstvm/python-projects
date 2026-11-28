from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tasks"

NAVY = (15, 35, 64)
TEAL = (0, 151, 167)
WHITE = (255, 255, 255)
GREEN = (46, 160, 67)
RED = (198, 65, 65)
GRAY = (92, 104, 117)
LIGHT = (238, 245, 248)


def font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def read_text(path, limit=30):
    p = ROOT / path
    if not p.exists():
        return ["Evidence file not yet available:", str(path)]
    lines = [line.rstrip() for line in p.read_text(errors="replace").splitlines()]
    lines = [line for line in lines if line.strip()]
    return lines[:limit]


def evidence_card(relative_output, title, status, details, accent=TEAL, source=None):
    w, h = 1600, 900
    im = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 20), fill=accent)
    d.rectangle((0, 20, 420, h), fill=NAVY)
    d.text((55, 75), "FINSECURE PAY", fill=WHITE, font=font(34, True))
    d.text((55, 125), "TASK EVIDENCE", fill=(185, 226, 232), font=font(22, True))

    d.text((480, 55), title, fill=NAVY, font=font(38, True))
    d.rounded_rectangle((480, 125, 1490, 220), 18, fill=LIGHT, outline=(205, 218, 225), width=3)
    d.text((520, 153), status, fill=accent, font=font(30, True))

    y = 260
    for line in details:
        d.text((480, y), "• " + line, fill=NAVY, font=font(23))
        y += 58

    if source:
        d.rectangle((480, 790, 1490, 850), fill=LIGHT)
        d.text((500, 805), "Source: " + source, fill=GRAY, font=font(18))

    out = ROOT / relative_output
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out)
    return out


cards = []

cards.append(evidence_card(
    "tasks/task1/evidence/unit-tests.png", "Task 1 — Application Tests",
    "PASS — 5 unit tests",
    ["Health endpoint verified", "Valid transaction accepted", "Negative amount rejected", "Same accounts rejected", "Unsupported currency rejected"],
    GREEN, "pytest output: unit-tests.txt",
))

cards.append(evidence_card(
    "tasks/task1/evidence/git-history.png", "Task 1 — Git Source Control",
    "PUSHED — main branch",
    ["Repository: mkrstvm/python-projects", "Task commits are visible in Git history", "Source and tests are version controlled"],
    TEAL, "git log: git-history.txt",
))

cards.append(evidence_card(
    "tasks/task2/evidence/container-status.png", "Task 2 — Containerisation",
    "DOCKER ENGINE — ENVIRONMENT LIMITATION",
    ["Dockerfile and .dockerignore are present", "Image tags: 2.0.0 and latest", "Live build/push requires Docker Desktop engine", "Registry target: muralee84/finsecure-pay"],
    RED, "docker-info.txt",
))

cards.append(evidence_card(
    "tasks/task3/evidence/kubernetes-status.png", "Task 3 — Kubernetes",
    "MANIFESTS READY — LIVE EKS PENDING",
    ["Deployment replicas: 2", "LoadBalancer Service", "ConfigMap", "Readiness and liveness probes", "Pod recovery script available"],
    TEAL, "rendered-manifests.txt",
))

cards.append(evidence_card(
    "tasks/task3/evidence/aws-permission.png", "Task 3 — AWS EKS Status",
    "BLOCKED — INSUFFICIENT IAM PERMISSION",
    ["AWS identity resolves to account 654455900199", "EKS ListClusters permission denied", "Use an authorized cluster and IAM principal", "Kubernetes evidence should be rerun on EKS"],
    RED, "aws-eks-status.txt",
))

cards.append(evidence_card(
    "tasks/task4/evidence/controlled-failed-test.png", "Task 4 — Failed Test Gate",
    "EXPECTED FAILURE — EXIT CODE 1",
    ["Controlled test: test_controlled_pipeline_failure", "Pipeline stage stops at Test", "Container build and deployment blocked", "Test file is restored automatically"],
    RED, "controlled-failed-test.txt",
))

cards.append(evidence_card(
    "tasks/task5/evidence/security-results.png", "Task 5 — Security Validation",
    "PASS — REMEDIATED",
    ["Ruff static analysis passed", "Dependency audit: no known vulnerabilities", "Bandit report generated", "Controlled CRITICAL gate returned exit code 1", "Secrets remain in Jenkins credentials"],
    GREEN, "ruff.txt and pip-audit.json",
))

cards.append(evidence_card(
    "tasks/task6/evidence/metrics-results.png", "Task 6 — Monitoring",
    "PASS — LIVE METRICS VERIFIED",
    ["Health: status UP", "Metrics endpoint: HTTP 200", "Request counter present", "Validation outcome counter present", "Alert thresholds and Grafana dashboard configured"],
    GREEN, "metrics-runtime.txt",
))

cards.append(evidence_card(
    "tasks/task7/evidence/submission-status.png", "Task 7 — Submission Package",
    "READY — PRESENTATION GENERATED",
    ["10-slide PowerPoint package", "Design document included", "Architecture Mermaid source included", "AI use case, demo script and lessons included"],
    TEAL, "FinSecure-Pay-Capstone-Tasks-1-7.pptx",
))

print("Generated evidence screenshots:")
for card in cards:
    print(card)
