from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

output = "/Volumes/tech/python-projects/NUS-DEvOps_Course/module 28/Required_Assignment_28_1.pdf"

doc = SimpleDocTemplate(
    output,
    pagesize=A4,
    rightMargin=18*mm,
    leftMargin=18*mm,
    topMargin=16*mm,
    bottomMargin=16*mm,
    title="Required Assignment 28.1: Applying AI to Cloud Security and DevSecOps",
)

styles = getSampleStyleSheet()
title = ParagraphStyle("title", parent=styles["Heading1"], fontSize=15, leading=18, spaceAfter=10)
question = ParagraphStyle("question", parent=styles["Heading2"], fontSize=11.5, leading=14, spaceBefore=6, spaceAfter=3)
body = ParagraphStyle("body", parent=styles["BodyText"], fontSize=9.5, leading=13, alignment=TA_LEFT)

story = [Paragraph("Required Assignment 28.1: Applying AI to Cloud Security and DevSecOps", title)]

sections = [
("Q1: Cloud Threat Model and Shared Responsibility",
"""The cloud provider is responsible for securing the cloud itself—physical facilities, core hardware,
network infrastructure, hypervisors, and managed-service platforms. The customer remains responsible
for configuration and security in the cloud: identity and access management, application code and data,
workload configuration, operating systems for non-managed compute, encryption, and network access rules.
Responsibilities vary for IaaS, PaaS, and SaaS, so the application owner must verify the applicable model.
<br/><br/>One cloud-specific threat is <b>misconfigured object storage</b>, for example an accidental public read
ACL on a sensitive bucket. It affects the <b>cloud data/storage layer</b> and the identity and configuration
layer that controls access."""),
("Q2: Selecting an ML Technique for Security",
"""<b>Supervised classification</b> needs a labelled event set—for example, login, API, container, and network
records tagged as malicious or benign—to train a model that recognises known attack patterns.
<br/><br/><b>Unsupervised anomaly detection</b> needs primarily unlabelled baseline event data, though a small
labelled validation set may be used to tune it. It learns normal behaviour and scores deviations as potential
threats.
<br/><br/>Anomaly detection can flag unfamiliar activity, such as a previously unseen API sequence or unusual container
behaviour, without requiring a prior label or signature for that exact attack."""),
("Q3: AI-Driven Vulnerability Assessment and Penetration Testing",
"""A traditional scanner is periodic and produces high volumes of findings, often with limited business context,
which can leave important vulnerabilities unprioritised.
<br/><br/>AI can combine exposure, exploit availability, asset criticality, code changes, and threat intelligence to
produce contextual risk scores and continuously retest likely paths. It can also generate and adapt test cases
based on observed application behaviour. Human testers remain essential because AI can miss business logic
flaws, produce false positives or negatives, and cannot fully judge real-world impact or safely determine a
rule for aggressive testing."""),
("Q4: AI-Assisted DevSecOps and CodeQL",
"""CodeQL performs query-based static analysis of source code and dependencies in the CI/CD pipeline. It builds
or interprets a code model, detects data-flow and control-flow patterns such as unsafe input reaching a sink,
and reports them as findings with traceable locations.
<br/><br/>A policy gate should fail or hold the pull request and deployment when the finding is high risk—for example,
confirmed exploitability and a critical impact—or require documented remediation or approved risk acceptance.
The gate may also notify the developer and security team while lower-severity findings follow a warning or
backlog workflow."""),
("Q5: SIEM, SOAR and Automated Response",
"""A SIEM <b>collects, normalises, correlates, and retains</b> security events from identity, network, cloud, and
application sources. It detects alerts and gives analysts context and timelines.
<br/><br/>A SOAR <b>executes and orchestrates response</b> through documented playbooks. Given a high-risk login from a
new country, a SOAR playbook could challenge the user with MFA or temporarily suspend the session/account.
Automation risks disrupting a legitimate user, blocking access due to a false positive, or losing useful evidence.
Therefore, it should use reversible or scoped actions and require human approval for account suspension or
other high-impact changes unless the organisation has a pre-approved threshold."""),
]

for heading, text in sections:
    story.append(Paragraph(heading, question))
    story.append(Paragraph(text, body))

story.append(Spacer(1, 4*mm))

doc.build(story)
print(output)
