# Y9 Digital Technology sites: requirements (draft for approval)

First drafted 18 November 2026; updated 27 November 2026. Based on the requirements whiteboard, the Techquity Y9 Digital 2027 pages and the KHS Brand Guidelines (February 2025).

## 1. Purpose and users
- There are **two separate sites**:
  - A **student site**, used in class and at home. This is version 1.
  - A **teacher site**, used for presenting in class. This comes later.
- Teachers must be able to **teach each lesson with no other preparation**. The teacher lesson packs (section 3) are how this happens.

## 2. Accuracy and source of truth
- The programme plan is the authority. It will change after the pilot, so content must be easy to update.
- **Nothing in the plan or curriculum may be dropped.** Every lesson set is checked against the plan and the Y9 statements (see the coverage check in section 9).
- **Coverage is checked by concept, not by wording** (agreed 19 Nov). Curriculum documents are written in teacher language. Student material and the plan use our own phrasing that suits our students. A curriculum element is met when its idea is taught, even if its exact words don't appear.
- Teacher content is in **plain language only**. Plan wording is used as the source, not quoted.
- **The teacher signs off** all content before it is shared.
- **Lesson order:** student pages follow the plan's lessons, not Techquity's numbering.
- **Lesson codes** (CS1–CS6, PR1–PR4, V1–V5) are for internal planning and coordination only. Each lesson has its own title, and students see the title, not the code.
- **Open:** the plan's coverage map and its lesson rows disagree on about 18 curriculum codes (DMI and DT; see section 10). This affects only the teacher site's curriculum page, not version 1. Suggestion: use the lesson-row codes and fix the plan after the pilot.

## 3. Teacher content (after version 1)
- Each lesson includes:
  - slides to present
  - a lesson script with timings
  - worked answers.
- Software is taught through step-by-step screenshot guides (Thonny, the vector editor, Teachable Machine).
- Lesson pages show the curriculum code only. Each code links to a separate curriculum page.
- No assessment guidance yet.

## 4. Student site (version 1)
- **Tools:** reuse good existing tools, as Techquity does (for example CS Field Guide binary cards and web-based Python tools). We build our own only where nothing suitable exists, and check every external tool works on school Chromebooks without a login.
  - Built so far (no outside libraries; each has a site page and a Google Sites copy, and can be embedded in a lesson): Search race, Sorting Lab, Bubble sort demo, Selection sort demo, Quicksort demo, Binary cards, Decimal to binary demo, Character codes, Binary to text converter, Pixel grid, Same picture, different sizes, Colour mixer.
- **Workbook** (agreed 19 Nov; updated 26 Nov): each unit has **one printable, an A4 unit workbook** (PDF), which the school printers fold into a booklet. It holds every lesson's pages (one page or double-sided), plus a cover and Notes pages. There are no separate worksheet downloads: each lesson page links to the unit workbook.
  - Each lesson's pages are split into titled sections. There are no section letters, and the site doesn't refer to letters or page numbers (26 Nov). Every page except the cover has a faint page number at the bottom.
  - Headings and structure are pre-printed.
  - Instructions are limited to one short sentence per box.
  - There are no keys, and open fields are used rather than tick boxes.
  - The workbook and the lesson page use the same words.
- Nothing is saved or submitted on the site. Evidence goes in through other means, such as the workbook.
- **Plain language for concepts** (agreed 20 Nov): student pages teach the idea, not the technical term. For example, "a step that makes a choice" rather than selection or IF, and "a step that repeats" rather than iteration or REPEAT. Curriculum and pseudocode terms are teacher language.
- Accessibility:
  - standard Y9 reading level, with low reading load (short sentences, one step per line)
  - dyslexia-friendly (left-aligned text, generous spacing, short lines, no italics for body text)
  - works with screen readers and read-aloud tools.
- **Page style:** one page per lesson, titled with the lesson's own title. Each page follows the science of learning structure:
  - Do now
  - I do, We do and You do, with an optional **Challenge** task (renamed from "Stretch" on 20 Nov)
  - Exit pass.
- Design principles from Unit 3A (contrast, alignment, balance, consistency) are applied well but not labelled.

## 5. Structure and navigation
- **Student site:** home (three unit cards with icons) → unit page (icon, introduction, "By the end of this unit" goal, lesson cards) → lesson page.
- **Teacher site (later):** organised by unit, then lesson, with a lesson grid on its home page.
- No links to school systems.

## 6. Look and feel: KHS brand guide, light touch (internal site)
- **Colours:**
  - Navy `#202657` is dominant.
  - Light Blue `#cadbe3` and White `#ffffff` complete the main palette.
  - Blue `#69b3e3` is an accent.
  - Yellow `#ffd41c` is used sparingly.
  - No other colours.
- **Type:**
  - Headings are Georgia Regular in sentence case (Gelasio in PDFs).
  - Body text is Montserrat, in black.
  - All text is left-aligned with a ragged right edge.
  - Lines are 45–70 characters long.
  - No outlines or shadows on text.
- **Logo:** on the website, the full colour light logo on navy in the header, switching to the crest badge on phones. On worksheets, the dark logo on white. The logo is never altered.
- **Pattern:** a light, optional use of the weave pattern, or the Poutama pattern (whose steps represent levels of attainment). Not used yet.
- **Headings are navy, not the guide's blue.** Blue `#69b3e3` on white has a contrast ratio of about 2.3:1, below the accessibility minimum. Blue is used only for accents and on navy backgrounds.
- **Tone:** professional for teachers; friendly and direct for students. KHS values guide the voice.
- **Devices:** classroom projector or TV, laptops and Chromebooks.

## 7. Hosting and upkeep
- Students need **no login**. Claude-shared links require a Claude account, so they are not suitable for the student site.
- **Hosting** (decided 27 Nov): the source lives in a GitHub repository on the teacher's work account. GitHub Pages publishes it automatically every time a change reaches the main branch. Each publish checks the lesson files, makes the unit workbooks and builds the site; if any step fails, nothing is published. A custom school address (for example digital.kaiapoi.school.nz) is possible later through school IT.
- Each page is still a standalone web page, and each interactive has a bare copy for embedding in a Google Site.
- **Editing** (decided 27 Nov): the teacher edits lesson wording directly in VS Code (the lesson files are checked as you type), and works with Claude through Claude Code in VS Code on the same files. Pages CMS (browser-based forms) could be added later for colleagues who don't use VS Code.
- The programme plan, curriculum PDF, brand guide and logo originals are kept in `private/` on the teacher's computer and are never uploaded.
- No student data is collected.
- **Open:** whether school approval is needed (the teacher is checking); whether the repository is public (free GitHub Pages) or private (needs a paid plan).

## 8. Scope and timeline
- Version 1 is the **student site and its tools**, due by **the end of 2026**.
- The pilot runs in the teacher's own classes first.
- The build goes unit by unit: Computer Science, then Programming, then Vector Character.

## 9. Computer Science lesson titles (agreed 18 November 2026)
Titles come from Techquity's CS unit plan where the content matches the programme plan. New titles are marked ✱.

| Lesson | Plan code | Title |
|---|---|---|
| 1 | CS1 | Decomposing problems |
| 2 | CS1 | Exact instructions |
| 3 | CS2 | Bubble sort |
| 4 | CS2 | Comparing algorithms ✱ (renamed 23 Nov) |
| 5 | CS3 | Binary place value |
| 6 | CS3 | Binary conversion |
| 7 | CS4 | Encoding text |
| 8 | CS4 | Representing images (moved from 9, 26 Nov) |
| 9 | CS4 | Image size and storage ✱ (26 Nov; title to confirm) |
| 10 | CS4 | Hexadecimal colour ✱ (new, 26 Nov) |
| 11 | CS5 | How AI learns and makes predictions |
| 12 | CS6 | AI-assisted and source-based research |

Not used as separate lessons:
- **Techquity's "Pattern recognition, abstraction and algorithms":** this content moves into Lessons 1–3 (see the coverage check).
- **Techquity's "Quicksort and evaluating sorting algorithms":** both are part of Lesson 4 ("Comparing algorithms"). Students watch quicksort and compare its comparison counts with selection and bubble sort; doing quicksort themselves stays optional, as the plan treats it as an extension.

### Coverage check: nothing in the plan or curriculum is dropped
Each item the plan (CS1–CS6) and the Y9 DT/DMI statements require for this unit, and the lesson that covers it. Coverage is judged by concept (see section 2).

| Required content | Source | Lesson(s) |
|---|---|---|
| Decomposition | CS1; DT-K1 | 1 |
| Purpose, users, inputs, outputs, key steps | CS1; DT-P2 | 1–2 (conceptually covered; agreed 19 Nov) |
| Constraints, context | DT-P2 | Met across other units (agreed 19 Nov) |
| Sandwich/toast algorithm, tested literally and improved | CS1 | 2 |
| Abstraction | CS1; DT-K1 | 1–2 |
| **Pattern recognition** | DT-K1 (plan coverage: CS1–CS2) | **2 and 3. Must be taught; see note below.** |
| Sequence, selection, iteration | CS1 | 1–2 |
| Flowcharts and pseudocode | CS1; DT-P5 | 1–2 |
| Selection sort and bubble sort | CS2 | 3–4 |
| Quicksort (extension) | CS2 | 3 (Challenge: think of a faster way), 4 (watched in the We do; tried in the You do and Challenge) |
| Comparison counts, fair testing, evaluating algorithms | CS2; DT-K1 (evaluation); DMI-K4, DMI-P2, DMI-P3 | 3–4 |
| Binary place value and range of bits | CS3; DT-K2, DT-P3 | 5 |
| Binary encode and decode | CS3 | 6 |
| Character encoding (the plan also asks how it differs from a Caesar cipher: not taught, a deliberate deviation, 26 Nov) | CS4 | 7 |
| Text, numeric and Boolean values | CS4; DT-K2, DT-P3 | Numbers and Boolean values: CS 5–6 (binary; a bit is 1 or 0). Text: CS 7 (ASCII). Teacher's judgement, 27 Nov. Programming 3 (`str`, `int`, `bool`) reinforces. |
| Pixels; same image at different pixel dimensions | CS4 | 8 (pixels), 9 (pixel dimensions) |
| RGB and hexadecimal colour values | CS4; DT-P3 | 10 |
| Effect of representation on storage or display | CS4; DMI-K3, DMI-P2 | 9 |
| AI classifier: training data, input conditions, before/after results | CS5; DMI-K5, DMI-P5 | 11 |
| AI-assisted vs source-based research; impacts on people, places, environments; opportunity and risk | CS6; DMI-K1, K2, P1, P4; DT-K7, DT-P9 | 12 |

**Note on pattern recognition:** Techquity teaches this in its own Lesson 3, which we are not using. The plan's coverage for DT-K1 says it is taught in CS1–CS2. To make sure the idea is taught:
- Lesson 2 should include a task where students spot repeated steps in their algorithm and replace them with a loop.
- Lesson 3 should name the repeating compare-and-swap pattern in bubble sort.

(Lesson 1's counting-to-1000 Challenge also uses repetition.)

## 10. Programme plan: curriculum code check (18 November 2026)

Checked the Y9 Technology Programme Plan (Digital Technology) against Te Mātaiaho Technology Years 0–10 (Nov 2026), pp. 19 and 24. Only Unit 1 (CS), Unit 2 (PR) and Unit 3A (Vector) were checked.

**Strand statements**
Every DMI and DT statement in the plan matches the curriculum word for word. (The curriculum adds an example sentence to DMI-K1 about AI systems, which the plan leaves out.)

**Typos**
- CS6 lists its DT codes as "K7; P9". These should be DT-K7 and DT-P9.
- The overview calls Unit 2 "Python Programming" but its heading says "Programming".

**Coverage map vs lesson rows**
In these places the "Where taught and evidenced" column names a lesson whose row does not list that code:
- DMI-K4: PR4
- DMI-K8: V4. V5 lists it instead.
- DMI-P3: PR4
- DT-K1: PR3
- DT-P1: V3, V4
- DT-P4: PR1

In these places a lesson row lists a code that the coverage map does not mention:
- DMI-K4: CS1
- DMI-K5: CS6
- DMI-K7: V1
- DMI-P3: CS1
- DMI-P7: PR4, V1
- DMI-P9: PR4
- DT-K1: CS5
- DT-K5: V1
- DT-K7: PR4
- DT-P2: CS5
- DT-P6: PR1
- DT-P7: V1

DMI-P4 / V1 is conditional in the plan ("include V1 too if…"), so it was not counted.

These affect the future teacher site's curriculum page, not the student site.

## Still open
1. Whether school approval is needed.
2. How to handle the code mismatches in the plan (sections 2 and 10).
