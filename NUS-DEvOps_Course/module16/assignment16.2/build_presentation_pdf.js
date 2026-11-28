const fs = require('fs');
const path = require('path');
const PDFDocument = require('pdfkit');

const outPath = path.join(__dirname, 'GlobalLogistics_Assignment16_2_Presentation.pdf');
const diagramPath = path.join(__dirname, 'architecture_diagram.png');

const doc = new PDFDocument({ size: 'A4', margin: 50, bufferPages: true });
doc.pipe(fs.createWriteStream(outPath));

const contentWidth = doc.page.width - doc.page.margins.left - doc.page.margins.right;

function ensureSpace(heightNeeded) {
  const bottomLimit = doc.page.height - doc.page.margins.bottom - 28;
  if (doc.y + heightNeeded > bottomLimit) {
    doc.addPage();
  }
}

function drawTitle() {
  doc
    .font('Helvetica-Bold')
    .fontSize(20)
    .fillColor('#0b1f3a')
    .text('GlobalLogistics Corp: Multi-Cloud and Hybrid Architecture Proposal');

  doc
    .moveDown(0.15)
    .font('Helvetica')
    .fontSize(10.5)
    .fillColor('#334155')
    .text('Required Assignment 16.2 | Submission Date: 2026-08-02');

  const y = doc.y + 6;
  doc
    .moveTo(doc.page.margins.left, y)
    .lineTo(doc.page.width - doc.page.margins.right, y)
    .lineWidth(1)
    .strokeColor('#cbd5e1')
    .stroke();

  doc.moveDown(0.8).fillColor('black');
}

function sectionTitle(text) {
  ensureSpace(34);
  doc
    .moveDown(0.4)
    .font('Helvetica-Bold')
    .fontSize(13)
    .fillColor('#111827')
    .text(text);
  doc.moveDown(0.2).font('Helvetica').fontSize(10.5).fillColor('black');
}

function paragraph(text) {
  ensureSpace(24);
  doc.font('Helvetica').fontSize(10.5).fillColor('#111827').text(text, {
    width: contentWidth,
    lineGap: 2,
  });
}

function bullet(text) {
  ensureSpace(18);
  doc.font('Helvetica').fontSize(10.5).fillColor('#111827').text(`- ${text}`, {
    width: contentWidth,
    indent: 12,
    lineGap: 2,
  });
}

function drawTable(headers, rows, colWidths) {
  const tableX = doc.page.margins.left;
  const padding = 6;
  const lineColor = '#cbd5e1';
  const headerBg = '#e2e8f0';

  function rowHeight(cells, isHeader = false) {
    const fontName = isHeader ? 'Helvetica-Bold' : 'Helvetica';
    const fontSize = 9.5;
    let maxH = 0;

    for (let i = 0; i < cells.length; i += 1) {
      doc.font(fontName).fontSize(fontSize);
      const h = doc.heightOfString(String(cells[i]), {
        width: colWidths[i] - padding * 2,
        lineGap: 1,
      });
      if (h > maxH) maxH = h;
    }
    return maxH + padding * 2;
  }

  function drawRow(cells, y, isHeader = false) {
    const h = rowHeight(cells, isHeader);

    let x = tableX;
    for (let i = 0; i < cells.length; i += 1) {
      doc
        .lineWidth(0.7)
        .strokeColor(lineColor)
        .rect(x, y, colWidths[i], h)
        .fillAndStroke(isHeader ? headerBg : '#ffffff', lineColor);

      doc
        .font(isHeader ? 'Helvetica-Bold' : 'Helvetica')
        .fontSize(9.5)
        .fillColor('#111827')
        .text(String(cells[i]), x + padding, y + padding, {
          width: colWidths[i] - padding * 2,
          lineGap: 1,
        });
      x += colWidths[i];
    }
    return h;
  }

  const headerHeight = rowHeight(headers, true);
  ensureSpace(headerHeight + 10);
  let y = doc.y;
  y += drawRow(headers, y, true);

  for (const row of rows) {
    const h = rowHeight(row, false);
    ensureSpace(h + 6);

    if (doc.y > y) y = doc.y;
    if (y + h > doc.page.height - doc.page.margins.bottom - 28) {
      doc.addPage();
      y = doc.y;
      y += drawRow(headers, y, true);
    }
    y += drawRow(row, y, false);
  }

  doc.y = y + 4;
}

drawTitle();

sectionTitle('Architecture Diagram (Tasks 1, 2, and 3)');
paragraph('Figure 1 shows the submitted architecture image mapped directly to the three workload requirements from the case study.');

if (fs.existsSync(diagramPath)) {
  ensureSpace(365);
  doc.image(diagramPath, doc.page.margins.left, doc.y, {
    fit: [contentWidth, 335],
    align: 'center',
    valign: 'center',
  });
  doc.moveDown(0.2);
  doc
    .font('Helvetica-Oblique')
    .fontSize(9.5)
    .fillColor('#4b5563')
    .text('Figure 1: GlobalLogistics architecture mapped to Task 1, Task 2, and Task 3 workloads.', {
      width: contentWidth,
      align: 'center',
    });
  doc.moveDown(0.6).fillColor('black');
} else {
  doc
    .font('Helvetica-Bold')
    .fontSize(10.5)
    .fillColor('#b91c1c')
    .text('Architecture image not found: architecture_diagram.png');
  doc.moveDown(0.4).fillColor('black');
}

sectionTitle('Task 1: Cloud Delivery and Deployment Model Recommendations');
drawTable(
  ['Workload', 'Delivery Model', 'Deployment Model', 'Justification'],
  [
    [
      'Core route-optimisation algorithm (Python, custom kernel, GPU tuning)',
      'IaaS',
      'Hybrid Cloud',
      'Requires low-level operating system control, kernel modifications, and GPU tuning. Primary private environment with public cloud burst capacity handles peak demand.',
    ],
    [
      'Customer tracking portal with AI delivery-time predictions',
      'PaaS with managed AI services',
      'Multi-Cloud Public',
      'Supports instant global scaling, faster release cycles, and integrated AI analytics while reducing single-provider dependency.',
    ],
    [
      'Internal payroll and accounting platform',
      'PaaS plus regional managed database services',
      'Hybrid Cloud',
      'Sensitive financial records and data-residency laws require compliant in-country storage and strict governance controls.',
    ],
  ],
  [140, 95, 95, 222]
);

sectionTitle('Task 2: Resilience and Multi-Cloud Strategy');
bullet('Tracking portal runs in active-active mode across two public cloud providers and multiple regions.');
bullet('Global DNS/GSLB health checks remove unhealthy endpoints and reroute traffic automatically during outages.');
bullet('Stateless application design plus replicated data/event flows maintain service continuity and quick recovery.');
bullet('Vendor lock-in is reduced through container portability, provider-isolated IaC modules, open telemetry, and an AI provider abstraction layer.');
paragraph('High-availability mechanism during a major provider regional outage:');
bullet('1) Health checks detect failure and mark targets unhealthy.');
bullet('2) DNS/GSLB shifts user traffic to healthy regions/cloud provider.');
bullet('3) Queue-backed processing and replicated stores preserve continuity while failed zones recover.');

sectionTitle('Task 3: Shared Responsibility Matrix');
drawTable(
  ['Responsibility Area', 'Cloud Provider', 'GlobalLogistics Corp', 'Notes'],
  [
    [
      'Physical security and cooling of server racks',
      'Yes',
      'No',
      'Public cloud facility infrastructure is managed by the provider.',
    ],
    [
      'Guest OS patching for route-optimisation IaaS servers',
      'No',
      'Yes',
      'Customer owns operating system maintenance because of custom kernel requirements.',
    ],
    [
      'Runtime dependencies and platform framework management on tracking portal (PaaS)',
      'Mostly Yes',
      'Partial',
      'Provider manages platform runtime; customer manages application dependencies and compatibility testing.',
    ],
    [
      'Application-level data encryption and IAM permissions',
      'Partial (tools)',
      'Yes (policy and enforcement)',
      'Customer defines key usage, access control, and least-privilege policies.',
    ],
  ],
  [190, 75, 110, 177]
);

sectionTitle('Task 4: Future-Proofing with IaC and Serverless');
bullet('Infrastructure as Code using Terraform or OpenTofu standardizes provisioning across clouds and enforces policy checks for residency, encryption, and tagging.');
bullet('Serverless event-driven functions are suitable for notifications, enrichment, and asynchronous processing with pay-per-use pricing.');
bullet('Combined IaC plus serverless adoption improves release speed, scalability, reliability, and cost efficiency for new microservices.');

doc.end();
