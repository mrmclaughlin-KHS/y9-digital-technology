# Y9 Digital Technology student site: working rules for Claude

This repository builds the Kaiapoi High School (KHS) Year 9 Digital Technology **student site**, published with GitHub Pages. The teacher you're working with leads the project and signs off all content. `README.md` explains how the build works. `docs/` holds the decisions and the lesson-by-lesson review.

## How to work with this teacher
- **Don't get ahead.** Work only on what was asked. Propose structure or options first, and wait for the go-ahead before writing new lesson content. The teacher gives the professional interpretation, lesson by lesson.
- **Ask before deciding** anything that affects teaching or the curriculum. Small layout and wording fixes are fine to make.
- After any change, run `python3 build.py`. It checks the lesson files first, then builds into `dist/`. Check the affected pages, then say briefly what changed.
- If you changed a workbook page (`worksheets/*.html`), also run `python3 tools/make_workbook.py`. It stops if any page is too tall for A4.
- **Git:** don't commit or push unless the teacher asks. Pushing to `main` publishes the live site within a few minutes. Write commit messages in plain words.
- Explain things to teachers in plain language. Many staff using this aren't digital technology specialists.
- Keep pages simple and not dense.

## Source of truth and accuracy
- The **programme plan** is the authority. It will be revised after the pilot. The teacher keeps it in `private/` (not uploaded): `private/programme-plan/`.
- The curriculum is *Technology Years 0–10, November 2026*: Design, Make and Innovate is on p. 19 and Digital Technology on p. 24. It's in `private/curriculum/`. The brand guide and logo originals are in `private/brand/`. `private/README.md` lists what's there.
- If `private/` isn't there, ask the teacher for the document rather than guessing what it says.
- **Nothing in the plan or curriculum may be dropped.** Check coverage **by concept, not by wording**. An element is met when its idea is taught.
- Deliberate deviations are recorded in `docs/cs-lesson-review.md`, so the plan can be updated after the pilot. So far:
  - The Caesar cipher is skipped.
  - A real sandwich is used in Lesson 2.
  - Text, number and Boolean values are covered by binary (Lessons 5–6) and ASCII (Lesson 7), and reinforced in Programming Lesson 3.
- Lesson codes (CS1–CS6, PR1–PR4, V1–V5) are **internal only**. Students see lesson titles, never codes.
- Techquity (techquity.co.nz) is a source of activities and videos. Paraphrase it, never copy it, and credit it on pages that use it. One exception (teacher, 1 Dec 2026): the four reading code quizzes in `quizzes/` use Techquity's questions (CC BY-NC-SA 4.0). The credit is kept in each quiz file but not shown for now: licensing is to be done for the whole site later (teacher, 2 Dec). Our lesson order follows the plan, not Techquity's.
- The Programming Lessons 1–3 material was prepared by another KHS teacher. Credit them by name if the teacher provides it.

## Lesson pages
Each lesson is one file, `lessons/<unit>/lesson-NN.json`, holding its title, plan code and content. The number in the file name sets the lesson order (no gaps). `site.json` holds only unit details and the interactives list.

Every lesson follows the same structure. Don't change it without asking.
1. **Do now:** either retrieval questions with a "Show answers" toggle, or a short task. Use `"doNow": false` only where the teacher has asked for no Do now (Computer Science Lesson 6).
2. **I do · Watch**, **We do · Try together** and **You do · Your turn**. I do and We do can be combined into one box (`iWeDo`). Several rounds of all three are allowed.
3. **Challenge:** an optional extra in a dashed box. Call it "Challenge", never "Stretch". Use `"stretch": false` for no Challenge.
4. **Exit pass:** short questions.

Other rules:
- Lessons that are in the workbook show a "Download (PDF, A4) Unit workbook" button.
- **No section letters, and no page-number references** anywhere on the site.
- Use the same words on the lesson page and in the workbook.
- External tools open in a new tab, with a link reading "Open the {name} ↗". Outside games embedded in a frame get the same link underneath.
- In the Claude preview, embedded videos and frames show as blocked. That's the preview, not the site: they work on the live site.

## Student language
- Year 9 reading level with a low reading load: short sentences and one step per line.
- Dyslexia-friendly and screen-reader friendly. Every phase has a real heading.
- **Computer Science and Vector Character:** teach the concept in plain language, not the vocabulary ("a step that makes a choice", not "selection").
- **Programming:** code terminology is allowed, and the language must be **precise and consistent** (the same word for the same thing every time).
- Hexadecimal (Lesson 10) is taught as intuition about colours, not the maths.
- Tone: friendly and direct for students, professional for teachers.

## Workbook: the only printable
- **The workbook is optional** (teacher, 2 Dec 2026): every lesson must work with or without it, as the teacher prefers. So the lesson page always has the whole task, and the workbook is another place to do it.
- **One A4 workbook per unit**, which the school printers fold into a booklet. It's made from the cover, then every lesson marked `"workbook": true` in lesson order, then Notes pages, to a multiple of 4 pages.
- Each lesson's pages are `worksheets/<prefix>-lesson-NN.html` (`cs`, `pr` or `vc`), and each lesson is one or two A4 sides.
- A two-sided lesson always starts on an even (left) page.
- Boxes have plain headings and no letters. Pre-print headings and structure, so students only write their thinking.
- Each box has one short instruction. No keys or legends, and open fields rather than tick boxes (except quizzes, which are multichoice).
- Leave space for the Do now answer and the exit pass where the lesson uses them.
- Every page except the cover has a faint page number. The site never refers to page numbers.

## Interactives
- Interactives are in `interactives/<slug>.html` and listed in `site.json` under `interactives`.
- Each one gets a site page and a bare `-embed.html` copy for embedding in a lesson or a Google Site. The embeds resize themselves.
- Add one to a lesson with `"embed": "<slug>"`, or `"embed": "<slug>?mode=..."` for options.
- Use no outside libraries, and make sure they work on school Chromebooks, on phones and on a projector.
  - One exception (teacher, 3 Dec 2026): `interactives/python-debug/`, our copy of Steve Rodkiss's Python debugging tool, loads real Python (Pyodide) and its code editor from the internet. It's a whole folder, copied to the site as it is; its exercise sets are in `interactives/python-debug/sets/`.
- Check answers and logic with a script before saying a tool works.

## Branding: KHS Brand Guidelines 2025, light touch
- Navy `#202657` is dominant, with Light Blue `#cadbe3` and White.
- Blue `#69b3e3` is an accent only, because it fails contrast as text on white.
- Yellow `#ffd41c` is used sparingly. No other colours.
- Headings are Georgia on the web and Gelasio in PDFs, in sentence case and navy. Body text is Montserrat, left-aligned, with no italics.
- Never alter the logo.
- The fantail motif is called **Te Kōtore** in the brand guide (the tail feathers of the pīwaiwaka). It may be used as a watermark or decorative feature.

## Privacy and scope
- **No logins and no student data.** Nothing is saved or submitted on the site.
- Version 1 is the student site, piloted in the teacher's own classes.
- Build order: Computer Science, then Programming, then Vector Character.
- A teacher site (slides, scripts, worked answers, curriculum page) comes later.
- Open items are listed in `docs/cs-lesson-review.md` and `docs/requirements-v1-draft.md`.
