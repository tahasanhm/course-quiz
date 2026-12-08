"""Build the certificate quiz as a Word file, correct answers in bold.

Usage: python -I build_quiz_docx.py quiz.json out.docx [--expect N] [--plain]
--expect N  warn unless the quiz has exactly N questions (the number the user chose).
--plain     make a student copy with no bold answers.
"""
import json, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

L = 'ABCD'


def check(data, expect=None):
    qs, warn = data['questions'], []
    if expect is not None and len(qs) != expect:
        warn.append(f'{len(qs)} questions (expected {expect})')
    if not 3 <= len(qs) <= 30:
        warn.append(f'{len(qs)} questions (allowed range is 3-30)')
    for i, q in enumerate(qs, 1):
        if len(q['options']) != 4:
            warn.append(f'Q{i}: {len(q["options"])} options (expected 4)')
        if not 0 <= q['answer'] < len(q['options']):
            warn.append(f'Q{i}: answer index out of range')
        for o in q['options']:
            if len(o.split()) > 3:
                warn.append(f'Q{i}: option over 3 words: {o!r}')
    letters = [L[q['answer']] for q in qs]
    for i in range(2, len(letters)):
        if letters[i] == letters[i - 1] == letters[i - 2]:
            warn.append(f'Q{i - 1}-Q{i + 1}: same letter three times in a row')
    spread = {c: letters.count(c) for c in L}
    if max(spread.values()) - min(spread.values()) > 1:
        warn.append(f'uneven letter spread {spread} (counts should differ by at most 1)')
    return letters, spread, warn


def build(data, out, plain):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(s, m, Cm(2.3))
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(12)

    t = d.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run(data['title']); r.bold = True; r.font.size = Pt(20); r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    n = d.add_paragraph(); n.alignment = WD_ALIGN_PARAGRAPH.CENTER; n.paragraph_format.space_after = Pt(18)
    r = n.add_run('Choose one answer for each question.' if plain else 'Correct answers are shown in bold.')
    r.italic = True; r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    for i, q in enumerate(data['questions'], 1):
        p = d.add_paragraph(); pf = p.paragraph_format
        pf.space_before, pf.space_after, pf.keep_with_next = Pt(12), Pt(4), True
        p.add_run(f'{i}. {q["q"]}').bold = True
        for j, o in enumerate(q['options']):
            p = d.add_paragraph(); pf = p.paragraph_format
            pf.left_indent, pf.space_after, pf.keep_with_next = Cm(0.8), Pt(2), j < len(q['options']) - 1
            p.add_run(f'{L[j]}. {o}').bold = (j == q['answer']) and not plain
    d.save(out)


def verify(out, data, plain):
    bold = [p.text for p in Document(out).paragraphs
            if p.text[:2] in ('A.', 'B.', 'C.', 'D.') and any(r.bold for r in p.runs)]
    expected = [] if plain else [f'{L[q["answer"]]}. {q["options"][q["answer"]]}' for q in data['questions']]
    return bold == expected, bold


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    src, out = sys.argv[1], sys.argv[2]
    plain = '--plain' in sys.argv
    expect = int(sys.argv[sys.argv.index('--expect') + 1]) if '--expect' in sys.argv else None
    data = json.load(open(src, encoding='utf-8'))
    letters, spread, warn = check(data, expect)
    build(data, out, plain)
    ok, bold = verify(out, data, plain)
    print(f'Saved {out}')
    print('Answers:', ' '.join(letters), '| spread', spread)
    print('Bold check:', 'OK' if ok else 'MISMATCH', f'({len(bold)} bold answers)')
    for w in warn:
        print('WARNING:', w)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
