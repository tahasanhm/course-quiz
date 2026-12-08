# course-quiz

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-D97757.svg)](https://github.com/tahasanhm/course-quiz)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)

A Claude skill that turns a course deck or curriculum file into a simple final quiz, ready for a completion certificate.

Give it a `.pptx`, `.docx`, `.pdf`, `.md` or `.txt` file. Claude reads the slides and speaker notes, asks how many questions you want, writes that many multiple-choice questions on the main ideas, and saves a Word file with the correct answers in bold.

## What you get

- A question asking how many questions to make: 5, 10 (recommended), 15, 20, or any number from 3 to 30
- Short, plain questions that follow the course order
- 4 choices per question (A–D), each 1–3 words
- One correct answer per question, traceable to a slide or page
- Correct letters spread evenly (counts differ by at most 1, never three in a row)
- `Final_Quiz_<Course>.docx` saved next to the course file, correct answers in bold
- Optional plain student copy with no bold answers

### Example output

> **3. Which section heading should you use?**
> A. My Journey  B. My Superpowers  C. What I Bring  **D. Experience**
>
> **7. You have no exact number for a result. What should you do?**
> A. Guess one  **B. Show the scope**  C. Add a percentage  D. Delete the bullet

## How it works

1. **Reads the course.** Extracts slide text and speaker notes (or document text) in order.
2. **Asks how many questions.** Shows the course size (slides and modules) and offers 5, 10, 15, 20 or a custom number. If your request already includes a number, it skips this step.
3. **Finds the core ideas.** Frameworks, named rules, do/don't pairs and checklists. It skips blank slides, trainer-only notes and trivia.
4. **Writes the quiz.** Spreads the questions across modules in course order, with one clearly correct answer each.
5. **Builds and checks the Word file.** Bolds the correct answers, checks the question count, choice length and letter spread, then reads the file back to confirm.

## Install

The skill lives in the `course-quiz/` folder of this repo. Copy that folder into your Claude skills folder.

### Claude Code: for all your projects

macOS, Linux or Git Bash:

```bash
git clone https://github.com/tahasanhm/course-quiz.git
mkdir -p ~/.claude/skills
cp -r course-quiz/course-quiz ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/tahasanhm/course-quiz.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse -Force course-quiz\course-quiz "$env:USERPROFILE\.claude\skills\"
```

### Claude Code: for one project only

Run from the project folder. Everyone who works on that project gets the skill.

```bash
git clone https://github.com/tahasanhm/course-quiz.git /tmp/course-quiz
mkdir -p .claude/skills
cp -r /tmp/course-quiz/course-quiz .claude/skills/
```

### Python packages (needed once)

```bash
python -m pip install python-docx pypdf
```

Then start a new Claude Code session and type `/course-quiz`.

### Claude app (claude.ai or desktop)

1. Download `course-quiz.zip` from the [latest release](https://github.com/tahasanhm/course-quiz/releases/latest).
2. In Claude, open **Settings → Capabilities → Skills** and upload the zip.

Use the release zip, not GitHub's green **Code → Download ZIP** button. That button adds an extra `course-quiz-main` folder, so Claude can't find the skill.

### Check the install

Your skills folder should look like this:

```
~/.claude/skills/course-quiz/SKILL.md
```

If `SKILL.md` is one folder deeper (`course-quiz/course-quiz/SKILL.md`), move the inner folder up one level.

### Update

```bash
git -C course-quiz pull
cp -r course-quiz/course-quiz ~/.claude/skills/
```

### Remove

```bash
rm -rf ~/.claude/skills/course-quiz
```

### Requirements

- Python 3.9 or newer
- [`python-docx`](https://pypi.org/project/python-docx/)
- [`pypdf`](https://pypi.org/project/pypdf/), only for PDF sources

## Use

```
/course-quiz "path/to/Course_Deck.pptx"
```

You can also ask in plain words:

- "Make a final quiz from this deck"
- "Make 15 MCQs from this curriculum"
- "Do the same from this file"

The quiz is saved as `Final_Quiz_<Course>.docx` in the same folder as the course file. To get a copy for students without the bold answers, ask for a plain student copy.

## Run the scripts without Claude

From the `course-quiz/` folder:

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

## Repo layout

```
course-quiz/                      (this repo)
├── README.md
├── LICENSE
└── course-quiz/                  (the skill: copy this folder)
    ├── SKILL.md                  instructions Claude follows
    ├── LICENSE
    ├── README.md
    └── scripts/
        ├── extract_text.py       reads .pptx / .docx / .pdf / .md / .txt
        └── build_quiz_docx.py    builds and checks the Word quiz
```

`.ppt` and `.doc` files aren't supported. Save them as `.pptx` or `.docx` first.

## Contributing

Issues and pull requests are welcome at [github.com/tahasanhm/course-quiz](https://github.com/tahasanhm/course-quiz/issues).

## License

Released under the [MIT License](LICENSE).
