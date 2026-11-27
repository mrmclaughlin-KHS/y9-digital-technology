# Computer Science lessons: review list

First draft 19 Nov 2026; updated 26 Nov 2026. This is the state of each Computer Science student lesson page, for the lesson-by-lesson review with the teacher.

**How much Techquity content there was:**
- **Lessons 1–2:** full written tasks and exit checks.
- **Lessons 3–7:** mostly headings, with the activities embedded on Techquity's pages, so students follow a link to Techquity.
- **Lessons 8–12:** no task content yet, only learning intentions from Techquity's unit plan.

Techquity text was paraphrased, not copied, and each page that uses Techquity material credits it. Anything not covered shows on the page as a marked **Placeholder**.

**How coverage is judged (agreed 19 Nov):** by concept, not by wording. Curriculum documents use teacher language. Student material uses our own phrasing. A curriculum element is met when its idea is taught, even if its exact words don't appear.

**Key:** ✅ from Techquity · ✏️ written by Claude (check it) · 🧑‍🏫 reviewed with teacher · ⬜ placeholder · ⚠️ check against the programme plan · ✔️ resolved

| # | Title | Status | Do now | I do | We do | You do | Challenge | Exit pass |
|---|---|---|---|---|---|---|---|---|
| 1 | Decomposing problems | 🧑‍🏫 In review, worksheet made | Entry routine (teacher) | 🧑‍🏫 | 🧑‍🏫 | 🧑‍🏫 | 🧑‍🏫 | 🧑‍🏫 |
| 2 | Exact instructions | 🧑‍🏫 In review, restructured | Write the algorithm in pairs (teacher) | 🧑‍🏫 | 🧑‍🏫 | 🧑‍🏫 | 🧑‍🏫 flowchart only | 🧑‍🏫 reflection |
| 3 | Bubble sort | 🧑‍🏫 In review, worksheet made | Order 5 numbers by swapping, counting swaps (teacher) | 🧑‍🏫 Search race | 🧑‍🏫 scale + demo | 🧑‍🏫 Sorting Lab | 🧑‍🏫 faster way (teacher) | ✏️ 2 questions |
| 4 | Comparing algorithms | 🧑‍🏫 Sequence agreed, worksheet made | 🧑‍🏫 bubble sort recap + link to Lesson 3 | 🧑‍🏫 selection sort + demo | 🧑‍🏫 quicksort demo | 🧑‍🏫 Sorting Lab | 🧑‍🏫 quicksort on sorted weights | ✏️ 2 questions |
| 5 | Binary place value | 🧑‍🏫 Flow agreed 26 Nov, workbook page | ✏️ decimal place value | ✏️ teacher's binary cards | CS Field Guide cards | 🧑‍🏫 workbook box A | ✅ Binary Boxing | ✏️ |
| 6 | Binary conversion | 🧑‍🏫 Flow agreed 26 Nov, workbook page | ✏️ convert without cards | ✏️ written method + bytes | ✏️ 45 together | 🧑‍🏫 workbook box A + quiz (tool not chosen) | ✏️ binary fingers | ✏️ |
| 7 | Encoding text | Not reviewed | ✅ Binary refresh link | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| 8 | Representing images (moved from 9) | ✏️ Drafted 27 Nov, workbook pages | ✏️ zoomed picture hook | ✏️ Pixel Viewer + 4 key points | ✏️ mystery picture (house) + Pixel grid | ✏️ make and swap + Pixel grid | ✏️ run-length counting | ✏️ |
| 9 | Image size and storage (renamed) | ✏️ Drafted 27 Nov, workbook page | ✏️ bits recap | ✏️ image sizes tool + 4 points | ✏️ table rows 4×4, 8×8 | ✏️ table + choose a size | ✏️ phone photo | ✏️ |
| 10 | Hexadecimal colour (new) | ✏️ Drafted 27 Nov, workbook page | 🧑‍🏫 own image in Pixel Viewer | ✏️ Colour mixer + 4 points | ✏️ predict 3 codes | ✏️ predict 6 codes + make a colour | ✏️ school navy | ✏️ |
| 11 | How AI learns and makes predictions | Not reviewed | ⬜ | ⬜ | Quick, Draw! link (plan) | Teachable Machine link + safety note (plan) | ⬜ | ⬜ |
| 12 | AI-assisted and source-based research | Not reviewed | ⬜ | Traffic light link + safety note (plan) | ⬜ | ⬜ | ⬜ | ⬜ |

**Learning intentions:**
- **Lessons 1–7, 9, 11 and 12:** from Techquity's lesson pages or unit plan, reworded for students.
- **Lesson 4:** the second half ("compare… by counting comparisons") is from the programme plan.
- **Lessons 9 and 10:** Techquity's single Lesson 10 intention was split between them.
- **Lesson 8:** no intention yet.

**Printables (26 Nov):** the only printable is the A4 **Computer Science workbook** (`cs-workbook.pdf`, built by `tools/make_workbook.py`). It holds all the lesson pages below: Lesson 1 pages 2–3, Lesson 2 pages 4–5, Lesson 3 page 6, Lesson 4 page 7, plus the cover and a Notes page (8 pages). The separate worksheet PDFs were removed. Lesson pages link to the unit workbook. **Since 26 Nov (teacher):** workbook sections have no letters, the site has no "Workbook box" tags or page references, and every workbook page except the cover has a faint page number at the bottom. Letters mentioned in the notes below are historical. In the notes below, "worksheet" means that lesson's workbook pages.

## Lesson 1 decisions (19–20 Nov)
- **Worksheet:** a double-sided A4 worksheet, `worksheets/cs-lesson-01.html` → PDF.
  - Boxes: A (brushing your teeth), B (task map), C (precise instructions + partner fix), D (counting flowchart + Challenge, one shared space), E (exit pass).
  - No learning intention strip, no phase labels, no keys and no tick boxes. Box B has a "My task:" line instead.
  - Wording: "This part achieves", "what each job does", "Break the job down into actions", "Challenge".
- **Lesson page:** rewritten to match the worksheet's wording and order. Each section shows its box letter, and there's a download button under the learning intention.
- **Do now:** the class entry routine. Come in quietly, find your seat, get a pencil or pen ready.
- **Next:** the teacher is editing the page wording directly in `lessons/computer-science.json`.

## Things to check against the programme plan

**Lesson 1 (CS1)**
- ✔️ **DT-P2 is resolved (19 Nov).** Lessons 1–2 cover it conceptually:
  - outputs and key steps (task maps)
  - users (pairs follow each other's actions)
  - purpose (what each part achieves, what each job does)
  - inputs (jobs that need another job's output).
- ✔️ Constraints and context are met across the other units.

**Lesson 2 (CS1)**: restructured with the teacher, 20 Nov
- **Do now:** pairs write an algorithm for the teacher to make a sandwich (5 minutes). This recaps Lesson 1.
- **I do:** the teacher follows it literally, and students find the step that caused the problem.
- **We do:** pairs rewrite (removing unneeded detail, replacing same steps with one that repeats, adding a choice if it helps), then test with each other.
- **You do:** the teacher tests the perfected algorithm.
- **Challenge:** a flowchart, with a diamond for the choice. The toast game was removed.
- **Exit pass:** a reflection on how well the algorithm worked.
- **Plain language:** no IF/REPEAT keywords. "Algorithm" is kept (the teacher's word).
- **Curriculum elements:** all five CS1 elements are covered.
  - DMI-K4: the whole arc.
  - DMI-P3: exit question 3 ("Was it a good test?").
  - DT-K1: decomposition, abstraction, pattern recognition and algorithms, with evaluation in the exit pass.
  - DT-P2: Lesson 1, plus the user and key steps here.
  - DT-P5: design, test, debug and refine. Flowcharts are in Lesson 1 and this Challenge. Trace tables are in Programming.
- **Food (decided 20 Nov):** the teacher demo uses a **real sandwich, at the teacher's discretion**. Students use paper props for peer testing.
  - ⚠️ The plan's CS1 row says to model "without preparing food". Update the plan wording after the pilot.
  - Do an allergy check, and follow school food rules.
- **Later:** an alternative version of this lesson using props and a video, for teachers who won't use real food.
- ⚠️ **Open:** should You do say that the teacher tests *some* algorithms (not every pair)?
- ✔️ **Worksheet:** made (boxes A–E), and in the unit booklet.

**Lesson 3 decisions (20–23 Nov)**
- **Techquity links dropped.** All three tools are our own and embedded in the page (each also opens on its own page):
  - **Search race** (I do): the same face-down numbers in a jumbled list and a list in order; count flips to find a target. List length 10–100. Teaches *why* we sort (added 23 Nov at the teacher's request).
  - **Bubble sort demo** (We do): staged step-by-step animation, after the teacher's physical-scale demo. Simplified 23 Nov: lesson set only, always stops early, no intro text or setup options. The "same steps repeat" list stays as a support, even though it answers exit question 2 (teacher, 23 Nov).
  - **Sorting Lab** (You do): the rebuilt Gemini tool, lightest to heaviest, with Extra memory.
- **Do now (teacher):** order 42, 17, 88, 5, 63 by swapping two numbers at a time, counting swaps (changed from "move one number" on 23 Nov). Fewest possible is 3 swaps; bubble sort needs 5, a lead-in to the Challenge and selection sort.
- **Challenge (teacher):** think of a faster way to sort; show the teacher or a classmate. Leads into quicksort.
- **Exit pass (Claude, check):** why keep data in order (one example); the steps bubble sort repeats (names the pattern, for DT-K1 pattern recognition).
- **Worksheet (simplified 23 Nov):** `worksheets/cs-lesson-03.html` → `cs-lesson-03-bubble-sort.pdf`, one A4 page: A My notes (lined), B Exit pass. Only the exit pass is tagged with a box on the lesson page. Booklet: a two-sided worksheet now always starts on a left page (a Notes page is added before it if needed); still 8 pages.
- ⚠️ **Open:** the Sorting Lab's own text starts with "Challenge:", which could be confused with the lesson's Challenge box.
- ⚠️ **Open:** hand-in for the exit pass (none set; the booklet may be enough).

**Lesson 4 decisions (23 Nov)**
- **Focus (teacher):** compare selection sort with quicksort, which is notably faster. Selection sort is still taught (named in CS2). Quicksort is watched in the We do (the plan calls it an extension to observe); students try it in the You do and Challenge.
- **Complexity:** taught as how much more work (comparisons) a sort takes as the list grows. No formal notation (plan: "use counts rather than formal complexity notation").
- **Tools (ours, embedded):** Selection sort demo (I do), Quicksort demo (We do; first weight of each group is the chosen weight), Sorting Lab (You do). Techquity links dropped.
- **Lesson set counts (42, 17, 88, 5, 63, 29):** bubble sort 14 comparisons / 8 swaps; selection sort 15 / 2; quicksort 8 comparisons. With 10 weights selection sort always takes 45; quicksort usually about 20–25, but 45 on weights already in order.
- **Title (23 Nov pm):** renamed "Comparing algorithms" (teacher).
- **Challenge (fair test, reworded 23 Nov pm):** a paper task, because the Sorting Lab can't start with the weights in order: "Write 5 numbers that are already in order. Use quicksort on them and count the comparisons. Is it still faster? Why?" (Answer: 10 comparisons, the same as selection sort.) Covers "does one test prove an algorithm is always faster?".
- **Extra memory:** not mentioned on the page; students find it themselves (teacher).
- **Page density:** each section cut to one or two sentences; all three demos made more compact. Collapsible "open demo here" buttons are on hold (teacher, 23 Nov).
- **Do now (teacher):** bubble sort recap, with a link back to Lesson 3 for anyone stuck.
- **Exit pass (Claude, check):** what happened to comparisons for selection sort and quicksort with more weights (complexity, in counts); is quicksort always faster (fair test).
- **Worksheet:** `worksheets/cs-lesson-04.html` → `cs-lesson-04-comparing-algorithms.pdf`, one A4 page: A Do now (5 numbered lines), B Count the comparisons (You do: a row each for bubble sort, selection sort and quicksort; columns for 4, 6, 8 and 10 weights). The bubble sort row is pre-filled with the most it can take (6, 15, 28, 45), to save time; with stopping early, its real count depends on the starting order, C Exit pass. Booklet: cover, Lessons 1–2 (two pages each), Lessons 3–4 (one page each), one Notes page = 8 pages.

**Lessons 3–4 (CS2)**
- ⚠️ The plan's **fair-test comparison** is only partly covered: Lesson 3 records comparison counts. Lesson 4 covers the rest: more weights and new starting orders in the Sorting Lab, and the quicksort Challenge for "is one algorithm always faster?".

**Lessons 5–6 (CS3), drafted 26 Nov**
- Covers the plan's CS3 row, plus the parts of **DT-K2** (bits limit the range a number can be stored in) and **DT-P3** (use and interpret numbers in binary) that belong here. Text, true/false, image and colour representations stay in Lessons 7–10 and Programming Lesson 3.
- **Lesson 5:** Do now = decimal place value recap; I do = teacher's binary cards (16, 8, 4, 2, 1); We do = CS Field Guide cards; You do = workbook page (7 numbers to binary, 6 binary to numbers, "more bits" range questions: 31, 32, 63); Challenge = Binary Boxing; exit = 10110 (22) and why one more bit stores bigger numbers.
- **Lesson 6:** Do now = convert without the cards (the plan's "revisit without the model"); I do = written method, check by converting back, 8 bits = a byte (0–255); We do = 45 (00101101); You do = workbook page (6 numbers to 8-bit binary with a Check column, 5 binary to numbers, quiz score and one correction); Challenge = binary on ten fingers (to 1023); exit = 77 (01001101) and why bigger numbers need more bits.
- All workbook answers checked by code.
- **Lesson 6 rework, 26 Nov (teacher):** intention "convert decimal numbers into binary, and check by converting back". A combined **I do, We do** uses our **Decimal to binary demo** (8 places, 0–255: type a number or pick a random one, step forward and back through "does it fit? write 1 and take it away / write 0", then check by adding the place values marked 1), plus the byte note (0–255). **You do** = the Cisco Binary Game, embedded. **No Challenge.** Workbook page 9 holds only the Do now answers and the exit pass (binary test). Demo tested on 36 numbers including 0, 128 and 255 against Python.
- **Update 26 Nov (teacher):** Lesson 5 is **binary → decimal only**; decimal → binary is first taught in Lesson 6. Lesson 5 workbook page: 12 binary numbers to turn into decimal (3–31), "More bits", and the exit pass in box B (11001 = 25; why one more bit stores bigger numbers). Lesson 6 Do now changed to binary → decimal recap (01011 = 11). Lesson 5's I do, We do example now reads binary → decimal (0 0 1 0 1 = 5).
- **Changes 26 Nov (teacher):**
  - Our own **Binary cards** tool (3–8 cards, click to show/hide, binary and number shown, "biggest with these cards") is embedded in Lesson 5, where I do and We do are now one "I do, We do" box.
  - Lesson 6 You do links the **Cisco Binary Game** (learningnetwork.cisco.com/s/binary-game). ⚠️ Check it opens on a school Chromebook without a login.
  - Lesson 6 exit pass is a **written binary test** (8 questions) on a second workbook page (box B). Answers: 00001001; 10010110; 51; 197; 63; 255; 300 is more than 255, so it can't be stored in 8 bits (use more bits); bigger numbers need more place values. Lesson 6 is now workbook pages 10–11 (a Notes page sits at page 9 so its two sides face each other).
- ⚠️ **Open:** whether students need physical binary cards (a printable would have to go in the workbook).

**Lesson 7 (CS4)**
- ✔️ **Caesar cipher (decided 26 Nov, teacher):** not taught; students may not know it and it costs lesson time. ⚠️ The plan's CS4 row says to "distinguish character encoding from a Caesar cipher", so this is a deliberate change: update the plan wording after the pilot. The underlying idea (a character code is a shared, public agreement, not a way to hide a message) can still be said in one sentence without naming the cipher.
- Techquity's unit plan suggests local place names with macrons, such as Ōtautahi, to show why ASCII can't represent every name. Worth considering, with a check on spelling and cultural appropriateness.

**Lessons 8–10 reordered (26 Nov, teacher):** the planned Lesson 8 "Text, numbers and true/false values" lacked focus and was dropped. Lesson 8 is now "Representing images" (black-and-white pixels as bits), Lesson 9 is "Image size and storage" (pixel dimensions, effect on storage and display; title proposed by Claude, to confirm), and Lesson 10 is a new "Hexadecimal colour" lesson (RGB values in decimal and hex). (Lessons 9 and 10 swapped on 26 Nov, teacher.) ✔️ **Text, number and Boolean values (decided 27 Nov, teacher):** covered by teaching binary (Lessons 5–6: numbers; a bit is 1 or 0) and ASCII (Lesson 7: text). Programming Lesson 3 (`str`, `int`, `bool`) reinforces.

**Lesson 8 draft (27 Nov, Claude; teacher to review):** Do now = zoomed-in picture guess; I do = Pixel Viewer (CS Field Guide; desktop/projector) and four key points (pixels, numbers, 1 bit for black-and-white, rows of bits); We do = decode a mystery picture (a house) with our new **Pixel grid** tool (click or drag to paint, binary per row, type binary to draw, grid 4×4 to 16×16, Hide picture, bit count); You do = draw an 8×8 picture, write its binary, swap and draw a classmate's, check with the Pixel grid; Challenge = run-length counting ("2 white, 4 black, 2 white"); exit = shade 00111100, why 1 bit per pixel. Workbook pages 10–11. Elements: DT-P3, DT-K2.

**Lesson 9 draft (27 Nov, Claude; teacher to review):** I do = our **Same picture, different sizes** tool (smiley, heart or K at 4×4 to 64×64, each with pixels, bits and bytes) and four key points; We do = table rows 4×4 and 8×8 together, and the smallest recognisable size; You do = finish the table (16×16, 32×32) and choose a size for an app icon and a poster (DMI-P2 design choice); Challenge = 4000×3000 phone photo in black and white (12,000,000 bits = 1,500,000 bytes); exit = doubling width and height gives 4 times the bits, and one reason each for fewer and more pixels. Workbook page 12. Elements: DT-K2, DMI-K3, DMI-P2.

**Lesson 10 draft (27 Nov):** teacher decisions: Do now = students find and save a picture and load it into the Pixel Viewer; **intuition for colour codes only, no hexadecimal maths**. I do = our **Colour mixer** (red, green and blue sliders; #RRGGBB code with each pair described as none, a little, about half, a lot or full; type a code to see it; Hide colour for predictions) and four points; note that a colour pixel stores three amounts so needs more storage (DT-K2). We do = predict #00FF00, #808080, #800000; You do = predict six codes (#FFFF00 yellow, #00FFFF light blue, #FF00FF pink/purple, #000000 black, #FFFFFF white, #FF8000 orange) and "make a colour" (the plan's "explain an RGB colour"); Challenge = why school navy #202657 is dark blue; exit = #0000FF, why colour pixels need more storage. Workbook page 13; workbook now 16 pages (cover, 12 lesson pages, Notes). Elements: DT-P3, DT-K2.

**Lessons 8–10 (CS4)**
- ⚠️ The plan requires:
  - text, numeric and Boolean values
  - pixels, and the same image at different pixel dimensions
  - RGB and hexadecimal colour values
  - the effect on storage or display.
- None of this is written yet.

**Lesson 11 (CS5)**
- ⚠️ The plan requires a **before/after results table**, comparing limited data with improved data, and testing new angles or lighting.

**Lesson 12 (CS6)**
- ⚠️ The plan requires:
  - the existing research worksheet
  - comparing an earlier practice with a current one
  - intended and unintended impacts on people, places and environments
  - a reasoned recommendation about AI use.

## General decisions still open
1. **Do now:** only Lessons 1, 2 and 7 have one. Should later lessons retrieve from the previous lesson (plan: "revisit without the model next lesson")?
2. **Exit pass:** only Lessons 1–3 have one.
3. **Links to Techquity pages:** students land on Techquity's full page, with its own menus and other lessons. That's acceptable for now. Later we could build our own versions of the key activities (binary, sorting).
4. **Techquity's own errors**, noted for teachers:
   - Its Lessons 7 and 8 have swapped labels.
   - Its Lesson 7 resource link points to the quicksort document.
   - Its Lesson 10 page is titled "CS Lesson 5".
