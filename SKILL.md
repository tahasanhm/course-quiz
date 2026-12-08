---
name: course-quiz
description: Run with /course-quiz. Turn a course deck or curriculum file (.pptx, .docx, .pdf, .md, .txt) into a final quiz for a completion certificate. It first asks how many questions to write (5, 10, 15, 20 or a custom number), then writes that many. Every question is very simple, every answer choice is 1–3 words, and the correct answer is bold in a Word (.docx) file saved next to the source. Use whenever the user asks for quiz questions, MCQs, a final quiz, a certificate quiz or an assessment from a course, curriculum, training deck or slides, or says "do the same from this file".
license: MIT (see LICENSE)
---

# course-quiz

Run with `/course-quiz`, followed by a file or folder path. With no path, use the course files in the working directory; if there are none, ask for the file in one short line and stop.

The user approved this format for the AI Interview Simulator and ATS-Winning CV courses. Students who finish the quiz get a certificate, so the quiz checks the main ideas of the course. It isn't meant to trick anyone.

## Method

1. **Extract all the text.** Run `python -I scripts/extract_text.py "<file>" "<scratchpad>/course.txt"`. It reads slide text and speaker notes from .pptx, paragraphs and tables from .docx, and text from .pdf, .md and .txt. Then read the whole output. If a folder has an outline (.docx) and a deck (.pptx), use the deck for the content and the outline for the module structure. Don't report this step to the user yet.
2. **Ask how many questions to write.** Do this every time the skill runs, before writing any questions. Skip it only when the user's request already gives a number (e.g. "make 15 questions"). Ask with the AskUserQuestion tool (or as a short multiple-choice message if that tool isn't available), in the format under **Quiz size question** below. Then wait for the reply.
3. **Find the core ideas.** List the frameworks, named rules, do/don't pairs and checklists each module teaches. Skip blank slides, trainer-only directions, long copy-paste prompt templates and anything another quiz in the same folder already covers.
4. **Write the number of questions the user chose** (N below), spread across the modules in course order, weighted by how much of the course each module takes up.
   - No two questions test the same point. With 15 or more questions, go beyond the main frameworks to the smaller rules and checklists, but never to trivia (dates, tool brand names, slide titles).
   - Questions are one short, plain sentence. Use the course's own terms (e.g. "value bridge", "BLUF", "parsing").
   - Each question has 4 choices, A–D, and **every choice is 1–3 words**. If a concept can't be asked with 1–3-word choices, ask about a different point from that slide.
   - Exactly one choice is correct according to the course. The other three are plausible but clearly wrong by what the course teaches (e.g. the "avoid" side of a do/don't slide). No "all of the above", no trick wording, no negatives like "which is NOT".
   - Choices have similar lengths, so the right one doesn't stand out.
   - Spread the correct letters evenly: each letter is correct about N ÷ 4 times (the counts differ by at most 1), and the same letter is never correct more than twice in a row.
   - Every answer must be traceable to a slide or page. Don't use outside facts.
5. **Build the Word file.** Write the questions as JSON (format below) to the scratchpad, then run:
   `python -I scripts/build_quiz_docx.py quiz.json "<folder of source>/Final_Quiz_<Short_Course_Name>.docx" --expect N`
   The script bolds the correct choices, warns about any choice longer than 3 words, a wrong question count or an uneven letter spread, and reads the file back to check that exactly N answers are bold. Fix any warning and run it again.
6. **Deliver.** Send the .docx to the user. In the reply, give a link to the file, a compact table (# | question topic | correct answer | slide) and the letter spread. Say which parts of the source you left out. Offer, in one line, a plain student copy with no bold (`--plain`).

## Quiz size question

Before asking, count the content slides (or pages) and modules, leaving out blank, title and trainer-only slides. Put those numbers in the question, so the user can see how big the course is.

- **Question:** "How many quiz questions should I make for *<Course Name>*? It has <S> content slides across <M> modules."
- **Header:** `Quiz size`
- **Options** (single choice; the tool adds an "Other" box for a custom number):
  1. **10 questions (Recommended)**: "Standard certificate quiz. Covers the main idea of every module. About 5–8 minutes."
  2. **5 questions**: "Quick check of the biggest ideas only. About 3 minutes."
  3. **15 questions**: "Fuller coverage, including smaller rules and checklists. About 10 minutes."
  4. **20 questions**: "Most thorough. Covers nearly every section. About 15 minutes. Best for long courses (60+ content slides)."

If the course has fewer than 20 content slides, replace the 20 option with 3 questions ("Very short check. About 2 minutes.").

**Handling the reply:**
- A preset option or a number from 3 to 30 sets N.
- A number that the course can't support without repeats or trivia (as a rule of thumb, more than one question per 3 content slides): say so in one line, suggest the largest sensible number, and ask once more.
- A number below 3 or above 30, or a reply that isn't a number: ask once more and give the allowed range (3–30). If the reply is still unclear, use 10 and say so.

## JSON format

```json
{
  "title": "Final Quiz: ATS-Winning CV",
  "questions": [
    {"q": "Which CV layout is safest for an ATS?",
     "options": ["Two columns", "Single column", "Text boxes", "Complex tables"],
     "answer": 1, "source": "Slides 14–16"}
  ]
}
```

`answer` is the 0-based index of the correct option (0 = A).

## Document format

- A4, Calibri 12 pt, a centred navy title "Final Quiz: <Course Name>" and an italic line under it: "Correct answers are shown in bold."
- N numbered questions in bold, with A–D choices indented beneath. Only the correct choice is bold. Each question stays on one page.
- No separate answer key in the file, because the bold answers are the key.

## Example (approved)

**3. Which section heading should you use?**
A. My Journey  B. My Superpowers  C. What I Bring  **D. Experience**

**7. You have no exact number for a result. What should you do?**
A. Guess one  **B. Show the scope**  C. Add a percentage  D. Delete the bullet

## Revisions the user asked for (don't repeat these mistakes)

- Long scenario questions with full-sentence choices were too hard. Keep questions short and choices to 1–3 words.
- The output is a Word file with the correct answers bold, not only text in chat.
- Ask how many questions to make before writing them. Don't assume 10.
