# course-quiz

A Claude skill that turns a course deck or curriculum file into a simple final quiz, ready for a completion certificate.

Point it at a `.pptx`, `.docx`, `.pdf`, `.md` or `.txt` file. It reads the slides and speaker notes, asks how many questions you want, writes that many multiple-choice questions on the main ideas, and saves a Word file with the correct answers in bold.

## What you get

- A question asking how many questions to make: 5, 10 (recommended), 15, 20, or any number from 3 to 30
- Short, plain questions that follow the course order
- 4 choices per question (A–D), each 1–3 words
- One correct answer per question, traceable to a slide or page
- Correct letters spread evenly (counts differ by at most 1, never three in a row)
- `Final_Quiz_<Course>.docx` saved next to the source file, correct answers in bold
- Optional plain student copy with no bold answers

Example:

> **3. Which section heading should you use?**
> A. My Journey  B. My Superpowers  C. What I Bring  **D. Experience**

## Install

**Claude Code:** clone into your skills folder.

```bash
git clone <repo-url> ~/.claude/skills/course-quiz
```

**Claude app:** download the repo as a zip and upload it as a custom skill in Settings.

### Requirements

- Python 3.9 or newer
- `python-docx` (`pip install python-docx`)
- `pypdf`, only for PDF sources (`pip install pypdf`)

## Use

```
/course-quiz "path/to/Course_Deck.pptx"
```

Claude first asks how many questions you want, then writes the quiz. If you already gave a number ("make 15 questions from this deck"), it skips the question.

You can also ask in plain words: "make a final quiz from this deck", "MCQs from this curriculum", "do the same from this file".

## Scripts

You can run both scripts without Claude.

```bash
# 1. Pull slide text and speaker notes into a text file
python -I scripts/extract_text.py "Course_Deck.pptx" course.txt

# 2. Build the Word quiz from a JSON file
#    --expect N checks the question count; --plain makes a student copy
python -I scripts/build_quiz_docx.py quiz.json Final_Quiz_Course.docx --expect 10
```

`build_quiz_docx.py` checks the quiz before saving. It warns about a wrong question count, choices longer than 3 words, an uneven letter spread or the same letter three times in a row. Then it reads the file back to confirm that the right answers are bold.

### Quiz JSON format

```json
{
  "title": "Final Quiz: ATS-Winning CV",
  "questions": [
    {
      "q": "Which CV layout is safest for an ATS?",
      "options": ["Two columns", "Single column", "Text boxes", "Complex tables"],
      "answer": 1,
      "source": "Slides 14–16"
    }
  ]
}
```

`answer` is the 0-based index of the correct choice (0 = A).

## Files

```
course-quiz/
├── SKILL.md                  instructions Claude follows
├── LICENSE                   MIT
├── README.md
└── scripts/
    ├── extract_text.py       reads .pptx / .docx / .pdf / .md / .txt
    └── build_quiz_docx.py    builds and checks the Word quiz
```

## License

MIT © 2026 Mehadi Hasan. See [LICENSE](LICENSE).
