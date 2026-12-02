# Y9 Digital Technology student site

This repository holds the Kaiapoi High School Year 9 Digital Technology student site:

- a home page, a page for each unit, and a page for each lesson
- the interactive tools
- one printable A4 workbook per unit.

GitHub publishes the site automatically every time a change is synced to the `main` branch.

---

## First-time setup

1. **Open this folder in VS Code**: File → Open Folder.
2. **Publish it to GitHub.**
   - Open the Source Control panel (the branching icon on the left).
   - Choose **Publish to GitHub** and sign in with your work account.
   - Pick **public** or **private**. GitHub Pages is free for public repositories. Private ones need a paid plan.
   - The `private/` folder is set never to upload, so your copies of the plan, curriculum and brand guide stay on your computer.
3. **Turn on the website.**
   - On GitHub, open the repository and go to **Settings → Pages**.
   - Under **Build and deployment**, set **Source** to **GitHub Actions**.
   - Open the **Actions** tab and re-run **Publish site** (or just sync your next change).
   - After a couple of minutes, the site's address appears in Settings → Pages. It looks like `https://<your-account>.github.io/y9-digital-technology/`.
4. **Install the extensions VS Code suggests.** VS Code offers Claude Code when you open the folder.
   - Claude reads `CLAUDE.md` automatically, so it knows the project's rules.

---

## Making changes

### Change lesson wording
1. Open the lesson's file. Each lesson has its own, in its unit's folder: for example `lessons/computer-science/lesson-07.json` is Computer Science Lesson 7. Lessons with nothing written yet have every part ready and empty, to fill in.
2. Change the words between the quote marks.
3. Save.
4. In Source Control, write a short note (for example "Lesson 10: reword exit pass"), then choose **Commit** and **Sync Changes**.

The live site updates two or three minutes later.

**VS Code checks the lesson files as you type:**
- A red squiggle means something is wrong. Hover over it to see why.
- Hover over any part name, such as `"doNow"`, to see what it does.
- Press Ctrl+Space inside a block to see which parts are allowed there.

When editing:
- Keep the quote marks and commas.
- To use a double quote inside your wording, write it as `\"`.
- Parts whose names start with `_` are notes and never appear on the site.

### Things to change, and where

| To change… | Edit this |
|---|---|
| Anything on a lesson page, including its title | `lessons/<unit>/lesson-NN.json` |
| Lesson order | the numbers in the lesson file names (see below) |
| Unit introductions and goals, site name, the list of interactives | `site.json` |
| A workbook page | `worksheets/<cs/pr/vc>-lesson-NN.html` (ask Claude for anything beyond small wording changes) |
| Colours, fonts, spacing | `site.css` |
| Page layout (what every page contains) | `build.py` |
| An interactive tool | `interactives/<name>.html` |
| Decisions and the lesson-by-lesson review | `docs/` |

### The parts of a lesson

```json
{
  "title": "Hexadecimal colour",
  "code": "CS4",
  "intention": "read a colour code and predict what colour it makes.",
  "workbook": true,
  "doNow": { "text": "...", "prompts": ["..."], "tools": [{ "label": "...", "url": "https://..." }] },
  "cycles": [{
    "iDo":   { "text": "...", "steps": ["...", "..."], "embed": "colour-mixer" },
    "weDo":  "A box can also be just one line of text.",
    "youDo": { "text": "...", "steps": ["..."] },
    "stretch": { "text": "..." }
  }],
  "exitPass": { "questions": ["...", "..."] }
}
```

- **`title`** is what students see. Leave it as `""` until it's decided.
- **`code`** is the programme plan code, such as CS4. It's for planning only and never appears on the site.
- **`intention`** finishes the sentence "We are learning to…".
- **`explanation`** (optional) is a short explanation of the key idea, shown in the same box under the intention.
- **`doNow`** is either a task, written as above, or a list of retrieval questions: `[{"q": "Question?", "a": "Answer."}]`. Use `"doNow": false` for no Do now.
- **`exitPass`** can also have a `title` (instead of "Exit pass") and a `text` (one instruction above the questions).
- **`iWeDo`** replaces `iDo` and `weDo` with one combined box.
- **`stretch`** appears on the page as **Challenge**. Use `"stretch": false` for no Challenge.
- **Inside a box** you can use:
  - `text`: the main instruction
  - `steps`: a numbered list
  - `prompts`: lines with a blue rule beside them
  - `code`: a code example with line numbers
  - `diagram`: a picture from `diagrams/`, with a description for screen readers
  - `video`: a YouTube video with jump-to sections
  - `embed`: one of this site's interactives
  - `frame`: an outside website shown in the page
  - `tools`: links that open in a new tab
  - `more`: a collapsible explanation, optionally with a table
  - `note`: shown as "Remember: …"
  - `after`: a quiet extra for early finishers.
- **`workbook: true`** means the lesson has pages in the unit workbook, and the page shows the workbook button.
- An empty part (`""` or `[]`) shows on the site as a marked placeholder.

### Grouping lessons under headings
A unit in `site.json` can have `sections`: a heading and how many lessons come under it. The numbers must add up to the unit's lessons. Programming uses this.

### Adding, removing or reordering lessons
The number in a lesson's file name is its place in the unit: `lesson-01.json` is Lesson 1. The numbers must run 01, 02, 03 and so on with no gaps, or the check stops and says which number is missing.
- **To add a lesson at the end,** copy an empty lesson file and give it the next number.
- **To reorder or remove lessons,** rename the files so the numbers still run in order. If a lesson has workbook pages, rename its `worksheets/` page to match. Claude can do this for you.

---

## Previewing before you publish

Optional. You need Python 3 installed. On Windows, type `python` where this says `python3`.

```
python3 build.py
python3 -m http.server -d dist 8000
```

Then open http://localhost:8000 in your browser. `build.py` checks the lesson files first. If something's wrong, it tells you the unit, lesson and part, and doesn't build.

**Live preview (rebuilds by itself):** run `python tools/preview.py` instead, and open http://localhost:8000. Each time you save a file, the site rebuilds, so you only need to refresh the browser. If a lesson file has a mistake, it tells you what's wrong and keeps showing the last version that worked. Press Ctrl+C to stop it.

To make the workbook PDF on your own computer (also optional, because GitHub makes it when publishing):

```
pip install -r requirements.txt
python3 -m playwright install chromium
python3 tools/make_workbook.py
```

The workbook appears in `worksheets/`. If a page is too tall for A4, it says which one, and doesn't make the PDF.

---

## If the site didn't update

1. Open the repository's **Actions** tab on GitHub.
2. A red ✗ next to your change means the publish stopped, and the live site stayed as it was.
3. Click the ✗, then the failed step. It names the problem, for example "Computer Science lesson 10 > exitPass: …".
4. Fix it and sync again. Or ask Claude: "the publish failed, can you fix it?"

---

## What's in this folder

- `lessons/`: one file per lesson, in a folder for each unit. `site.json`: the units and interactives.
- `build.py`, `site.css`: the page layout and style.
- `interactives/`: the interactive tools.
- `diagrams/`: pictures used on lesson pages.
- `quizzes/`: the questions for the code quiz, one file for each set. To show one in a lesson: `"embed": "code-quiz?set=<file name>"`. The content check runs every program, to be sure its answer is right. To put one in the workbook: `<div data-quiz="<file name>"></div>` in the lesson's `worksheets/` page. Students circle an answer.
- `worksheets/`: the workbook pages, plus `tools/make_workbook.py`, which assembles them.
- `tools/check_content.py`: the content check. `tools/preview.py`: the live preview. `schemas/` holds the rules VS Code uses to check the lesson files.
- `assets/`: logos for the web. `fonts/`: Montserrat and Gelasio (free fonts under the SIL Open Font License), used for the workbook PDFs.
- `docs/`: `requirements-v1-draft.md` (what the sites must do, and the plan check) and `cs-lesson-review.md` (where each Computer Science lesson is up to).
- `.github/workflows/publish.yml`: the automatic publishing steps.
- `private/`: your local copies of the programme plan, curriculum, brand guide and logo originals, in folders listed in `private/README.md`. Never uploaded.
- `CLAUDE.md`: the working rules Claude follows in this project.
