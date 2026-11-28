from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

OUT = Path(__file__).with_name("FinSecure-Pay-Capstone-Tasks-1-7.pptx")
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(15, 35, 64)
TEAL = RGBColor(0, 151, 167)
BLUE = RGBColor(55, 125, 255)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(238, 245, 248)
GRAY = RGBColor(92, 104, 117)
GREEN = RGBColor(46, 160, 67)
RED = RGBColor(198, 65, 65)


def add_title(slide, title, subtitle=None):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.18))
    bar.fill.solid(); bar.fill.fore_color.rgb = TEAL; bar.line.fill.background()
    box = slide.shapes.add_textbox(Inches(0.7), Inches(0.45), Inches(12), Inches(0.75))
    p = box.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28); p.font.bold = True; p.font.color.rgb = NAVY
    if subtitle:
        s = slide.shapes.add_textbox(Inches(0.72), Inches(1.15), Inches(11.8), Inches(0.45))
        p = s.text_frame.paragraphs[0]; p.text = subtitle
        p.font.size = Pt(13); p.font.color.rgb = GRAY


def add_bullets(slide, bullets, x=0.8, y=1.55, w=11.8, h=4.9, size=20):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    for i, text in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.level = 0
        p.font.size = Pt(size)
        p.font.color.rgb = NAVY
        p.space_after = Pt(12)


def add_footer(slide, number):
    f = slide.shapes.add_textbox(Inches(12.1), Inches(7.08), Inches(0.7), Inches(0.25))
    p = f.text_frame.paragraphs[0]; p.text = str(number); p.alignment = PP_ALIGN.RIGHT
    p.font.size = Pt(9); p.font.color.rgb = GRAY


def add_card(slide, x, y, w, h, title, text, accent=TEAL):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb = LIGHT; shape.line.color.rgb = RGBColor(205, 218, 225)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(0.10), Inches(h))
    bar.fill.solid(); bar.fill.fore_color.rgb = accent; bar.line.fill.background()
    tb = slide.shapes.add_textbox(Inches(x+0.25), Inches(y+0.18), Inches(w-0.45), Inches(h-0.3))
    tf = tb.text_frame; tf.clear()
    p = tf.paragraphs[0]; p.text = title; p.font.size = Pt(16); p.font.bold = True; p.font.color.rgb = NAVY
    p = tf.add_paragraph(); p.text = text; p.font.size = Pt(12); p.font.color.rgb = GRAY


def add_link(slide, label, url, x, y):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(11.8), Inches(0.35))
    p = box.text_frame.paragraphs[0]
    p.text = f"{label}: {url}"
    p.font.size = Pt(11); p.font.color.rgb = BLUE


def add_picture(slide, image_path, x, y, w, h):
    slide.shapes.add_picture(str(image_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))


# Slide 1
slide = prs.slides.add_slide(prs.slide_layouts[6])
bg = slide.background.fill; bg.solid(); bg.fore_color.rgb = NAVY
shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.7), Inches(-0.8), Inches(4.5), Inches(4.5))
shape.fill.solid(); shape.fill.fore_color.rgb = TEAL; shape.line.fill.background()
tb = slide.shapes.add_textbox(Inches(0.85), Inches(1.25), Inches(8.8), Inches(2.2))
tf = tb.text_frame
p = tf.paragraphs[0]; p.text = "FinSecure Pay"; p.font.size = Pt(44); p.font.bold = True; p.font.color.rgb = WHITE
p = tf.add_paragraph(); p.text = "Automating a Cloud-Native DevOps Pipeline"; p.font.size = Pt(26); p.font.color.rgb = RGBColor(185, 226, 232)
p = tf.add_paragraph(); p.text = "Capstone — Tasks 1–7 | Individual implementation"; p.font.size = Pt(16); p.font.color.rgb = WHITE
add_footer(slide, 1)

# Slide 2
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "1. Project overview")
add_card(slide, 0.8, 1.55, 3.8, 2.2, "Business problem", "Deploy and operate a reliable transaction-validation API with repeatable builds, secure releases, and fast recovery.", TEAL)
add_card(slide, 4.75, 1.55, 3.8, 2.2, "Solution", "GitHub → Jenkins → Docker → EKS, supported by Prometheus, Grafana, security scanners, and notifications.", BLUE)
add_card(slide, 8.7, 1.55, 3.8, 2.2, "Outcomes", "Automated testing and deployment, two-pod availability, security gates, alerts, logs, rollback, and governed AI triage.", GREEN)
add_bullets(slide, ["Scope: application, container, Kubernetes, CI/CD, DevSecOps, observability, documentation and demo", "Core principles: versioned releases, least privilege, reproducibility, visibility and recovery"], y=4.05, h=2.1, size=17)
add_footer(slide, 2)

# Slide 3
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "2. Application and Git implementation")
add_bullets(slide, ["FastAPI endpoints: /health and /validate", "Rules: required IDs/accounts, positive amount, supported currency, and differing accounts", "pytest unit tests cover health, valid/invalid amounts, accounts and currency", "Prometheus /metrics endpoint exports requests, latency and validation outcomes", "Source maintained in GitHub; useful commits are separated by task and feature"], x=0.8, y=1.45, w=6.4, h=3.8)
add_picture(slide, Path(__file__).parents[2] / "task1/evidence/unit-tests.png", 7.45, 1.55, 5.0, 2.81)
add_picture(slide, Path(__file__).parents[2] / "task1/evidence/git-history.png", 7.45, 4.55, 5.0, 2.81)
add_link(slide, "GitHub repository", "https://github.com/mkrstvm/python-projects", 0.82, 5.55)
add_link(slide, "FinSecure Pay path", "https://github.com/mkrstvm/python-projects/tree/main/NUS-DEvOps_Course/finsecure-pay", 0.82, 6.02)
add_footer(slide, 3)

# Slide 4
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "3. Docker and Kubernetes deployment")
add_card(slide, 0.8, 1.55, 5.7, 2.1, "Docker", "Python 3.14 slim image, non-root runtime, port 8080, Docker health check, version and latest tags.", TEAL)
add_card(slide, 6.75, 1.55, 5.75, 2.1, "Kubernetes", "Amazon EKS target, LoadBalancer, ConfigMap, resource limits, rolling updates and liveness/readiness probes.", BLUE)
add_bullets(slide, ["Deployment replicas: 2", "Automatic recovery: Kubernetes recreates deleted pods", "Evidence locations: tasks/task2/evidence and tasks/task3/evidence", "Registry: https://hub.docker.com/repositories/muralee84"], y=3.95, h=2.3, w=6.0, size=16)
add_picture(slide, Path(__file__).parents[2] / "task2/evidence/container-status.png", 6.75, 3.95, 3.0, 1.69)
add_picture(slide, Path(__file__).parents[2] / "task3/evidence/kubernetes-status.png", 9.95, 3.95, 3.0, 1.69)
add_footer(slide, 4)

# Slide 5
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "4. CI/CD pipeline")
steps = ["Checkout", "Build", "Test", "Package", "Security", "Container", "Push", "Deploy"]
for i, step in enumerate(steps):
    x = 0.55 + i * 1.55
    c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(2.0), Inches(1.25), Inches(0.85))
    c.fill.solid(); c.fill.fore_color.rgb = LIGHT if i % 2 else TEAL
    c.line.color.rgb = TEAL
    p = c.text_frame.paragraphs[0]; p.text = step; p.alignment = PP_ALIGN.CENTER
    p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE if i % 2 == 0 else NAVY
    if i < len(steps)-1:
        ar = slide.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x+1.28), Inches(2.23), Inches(0.25), Inches(0.38))
        ar.fill.solid(); ar.fill.fore_color.rgb = GRAY; ar.line.fill.background()
add_bullets(slide, ["GitHub webhook or SCM polling triggers the Jenkinsfile", "A failed test stops before image build, push or deployment", "Docker and kubeconfig credentials are Jenkins-managed", "Parameterized rollback calls kubectl rollout undo", "Evidence: tasks/task4/evidence"], y=3.35, h=3.0, w=6.2, size=16)
add_picture(slide, Path(__file__).parents[2] / "task4/evidence/controlled-failed-test.png", 7.25, 3.35, 5.2, 2.93)
add_footer(slide, 5)

# Slide 6
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "5. DevSecOps and security")
add_card(slide, 0.8, 1.55, 3.75, 2.25, "Static and quality", "Ruff checks source and formatting. Bandit performs Python security analysis.", TEAL)
add_card(slide, 4.75, 1.55, 3.75, 2.25, "Dependency", "pip-audit identifies vulnerable packages. Remediation upgraded pytest and FastAPI; audit returns zero findings.", BLUE)
add_card(slide, 8.7, 1.55, 3.75, 2.25, "Container gate", "Trivy blocks HIGH or CRITICAL findings before Docker push or Kubernetes deployment.", RED)
add_bullets(slide, ["Controlled critical finding: blocked pipeline exit code 1", "Secrets: Jenkins credentials and kubeconfig—not source control", "Evidence: tasks/task5/evidence and security-reports/"], y=4.25, h=1.9, w=6.4, size=16)
add_picture(slide, Path(__file__).parents[2] / "task5/evidence/security-results.png", 7.35, 4.25, 5.2, 2.93)
add_footer(slide, 6)

# Slide 7
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "6. Monitoring, alerting and logging")
add_bullets(slide, ["Application metrics: HTTP requests, p95 latency, and validation success/failure", "Grafana dashboard: live request and validation panels", "Prometheus alert: no healthy targets or >50% validation failures", "Controlled alert: 120 invalid validations", "Jenkins Email Extension and Alertmanager webhook notifications", "Troubleshooting: kubectl logs, logs --previous, describe and events"], x=0.8, y=1.45, w=6.4, h=4.3, size=17)
add_picture(slide, Path(__file__).parents[2] / "task6/evidence/metrics-results.png", 7.45, 1.55, 5.0, 2.81)
add_footer(slide, 7)

# Slide 8
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "7. AI application and architecture")
add_card(slide, 0.8, 1.55, 3.8, 2.15, "AI use case", "Incident-anomaly detection and advisory triage for correlated metrics and logs.", TEAL)
add_card(slide, 4.75, 1.55, 3.8, 2.15, "Inputs", "Latency, HTTP status, validation counters, restarts, CPU/memory, Kubernetes events and logs.", BLUE)
add_card(slide, 8.7, 1.55, 3.8, 2.15, "Governance", "Advisory only; redact data; show evidence; preserve audit trail; human approval for actions.", RED)
add_card(slide, 2.0, 4.05, 4.4, 1.65, "Architecture", "GitHub → Jenkins → Docker Hub → EKS → Prometheus → Grafana/Alertmanager.", GREEN)
add_card(slide, 6.9, 4.05, 4.4, 1.65, "Benefits", "Earlier warning, faster incident correlation, less alert fatigue and release insight.", TEAL)
add_footer(slide, 8)

# Slide 9
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "Test results, recovery and key findings")
add_card(slide, 0.8, 1.55, 3.75, 2.1, "Application", "5 pytest tests passed; health and validation endpoints verified.", GREEN)
add_card(slide, 4.75, 1.55, 3.75, 2.1, "Security", "Ruff passed; dependency audit found zero vulnerabilities after remediation; Bandit report generated.", BLUE)
add_card(slide, 8.7, 1.55, 3.75, 2.1, "Operations", "Two replicas, probes, rolling update and pod recreation demonstrated as infrastructure becomes available.", TEAL)
add_bullets(slide, ["Controlled test failure returns exit code 1 and blocks deployment", "Controlled security finding blocks Push and Deploy", "Rollback uses a previous known-good ReplicaSet", "Live cloud evidence requires an authorized EKS cluster and Docker engine"], y=4.05, h=2.4, size=16)
add_footer(slide, 9)

# Slide 10
slide = prs.slides.add_slide(prs.slide_layouts[6]); add_title(slide, "Evidence, lessons learned and future improvements")
add_bullets(slide, ["GitHub project: https://github.com/mkrstvm/python-projects/tree/main/NUS-DEvOps_Course/finsecure-pay", "Docker Hub: https://hub.docker.com/repositories/muralee84", "Evidence index: tasks/README.md", "Design document: tasks/task7/evidence/design-document.md", "Architecture: tasks/task7/evidence/architecture.mmd", "Demo script: tasks/task7/evidence/demo-script.md"], y=1.45, h=3.3, w=7.0, size=14)
add_card(slide, 0.8, 4.75, 5.7, 1.55, "Lessons", "Immutable tags, separate secrets, probes, gates and logs improve delivery reliability.", TEAL)
add_card(slide, 6.75, 4.75, 5.75, 1.55, "Future improvements", "GitOps/Helm, TLS, managed secrets, autoscaling, ELK, SBOM/signing and human-governed AI triage.", BLUE)
add_picture(slide, Path(__file__).parents[2] / "task7/evidence/submission-status.png", 7.0, 1.45, 5.5, 3.1)
add_footer(slide, 10)

# Ensure evidence directory and save
OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUT)
print(OUT)
