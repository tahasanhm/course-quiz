"""Extract readable text from a course file for quiz writing.

Usage: python -I extract_text.py <file> [out.txt]
Supports .pptx (slide text + speaker notes, in slide order), .docx (paragraphs + tables),
.pdf (needs pypdf), .md and .txt. Writes UTF-8 to out.txt, or prints if no out path.
"""
import html, os, re, sys, zipfile


def _pptx_paras(xml):
    paras = re.findall(r'<a:p[ >].*?</a:p>', xml, re.S)
    return [html.unescape(''.join(re.findall(r'<a:t[^>]*>([^<]*)</a:t>', p))).strip() for p in paras]


def pptx(path):
    out = []
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        slides = sorted((n for n in names if re.fullmatch(r'ppt/slides/slide\d+\.xml', n)),
                        key=lambda n: int(re.search(r'(\d+)\.xml$', n).group(1)))
        for n in slides:
            i = int(re.search(r'(\d+)\.xml$', n).group(1))
            lines = [l for l in _pptx_paras(z.read(n).decode('utf-8-sig')) if l]
            out.append(f'=== Slide {i}')
            out.extend(lines)
            note = f'ppt/notesSlides/notesSlide{i}.xml'
            if note in names:
                nl = [l for l in _pptx_paras(z.read(note).decode('utf-8-sig')) if l and not l.isdigit()]
                if nl:
                    out.append('NOTES: ' + ' '.join(nl))
    return '\n'.join(out)


def docx(path):
    import docx as d
    doc = d.Document(path)
    out = [p.text for p in doc.paragraphs if p.text.strip()]
    for t in doc.tables:
        for r in t.rows:
            out.append(' | '.join(c.text.strip() for c in r.cells))
    return '\n'.join(out)


def pdf(path):
    from pypdf import PdfReader
    return '\n'.join(f'=== Page {i}\n{p.extract_text() or ""}' for i, p in enumerate(PdfReader(path).pages, 1))


def main():
    src = sys.argv[1]
    ext = os.path.splitext(src)[1].lower()
    if ext == '.pptx':
        text = pptx(src)
    elif ext == '.docx':
        text = docx(src)
    elif ext == '.pdf':
        text = pdf(src)
    elif ext in ('.md', '.txt'):
        text = open(src, encoding='utf-8', errors='replace').read()
    else:
        sys.exit(f'Unsupported file type: {ext} (convert .ppt/.doc to .pptx/.docx first)')
    if len(sys.argv) > 2:
        open(sys.argv[2], 'w', encoding='utf-8').write(text)
        print(f'Wrote {len(text):,} chars to {sys.argv[2]}')
    else:
        sys.stdout.reconfigure(encoding='utf-8')
        print(text)


if __name__ == '__main__':
    main()
