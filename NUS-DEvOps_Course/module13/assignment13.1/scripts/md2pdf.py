#!/usr/bin/env python3
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import fonts
import sys

def parse_markdown_lines(lines):
    elements = []
    styles = getSampleStyleSheet()
    h1 = ParagraphStyle('Heading1', parent=styles['Heading1'], fontSize=18, leading=22)
    h2 = ParagraphStyle('Heading2', parent=styles['Heading2'], fontSize=14, leading=18)
    normal = styles['BodyText']
    code_style = ParagraphStyle('Code', parent=styles['Code'], fontName='Courier', fontSize=8, leading=10)

    in_code = False
    code_buf = []

    for line in lines:
        if line.startswith('```'):
            if in_code:
                # end code block
                elements.append(Preformatted(''.join(code_buf), code_style))
                elements.append(Spacer(1, 6))
                code_buf = []
                in_code = False
            else:
                in_code = True
            continue

        if in_code:
            code_buf.append(line)
            continue

        s = line.rstrip('\n')
        if not s.strip():
            elements.append(Spacer(1, 6))
            continue

        if s.startswith('# '):
            elements.append(Paragraph(s[2:].strip(), h1))
            continue
        if s.startswith('## '):
            elements.append(Paragraph(s[3:].strip(), h2))
            continue
        if s.startswith('- '):
            elements.append(Paragraph('&#8226; ' + s[2:].strip(), normal))
            continue
        if s.startswith('```'):
            # already handled
            continue

        # inline code blocks: wrap with <font face="Courier"> if backticks present
        if '`' in s:
            parts = s.split('`')
            out = ''
            for i, p in enumerate(parts):
                if i % 2 == 1:
                    out += '<font face="Courier">%s</font>' % (p,)
                else:
                    out += p
            elements.append(Paragraph(out, normal))
        else:
            elements.append(Paragraph(s, normal))

    # if file ended inside a code block
    if in_code and code_buf:
        styles = getSampleStyleSheet()
        code_style = ParagraphStyle('Code', parent=styles['Code'], fontName='Courier', fontSize=8, leading=10)
        elements.append(Preformatted(''.join(code_buf), code_style))

    return elements


def main():
    if len(sys.argv) < 3:
        print('usage: md2pdf.py input.md output.pdf')
        sys.exit(2)
    inp = sys.argv[1]
    out = sys.argv[2]

    with open(inp, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    doc = SimpleDocTemplate(out, leftMargin=20*mm, rightMargin=20*mm, topMargin=20*mm, bottomMargin=20*mm)
    elems = parse_markdown_lines(lines)
    doc.build(elems)

if __name__ == '__main__':
    main()
