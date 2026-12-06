# Computer Science lessons: review list

Where each Computer Science lesson is up to, what was decided with the teacher, and what's still open.
Updated 30 Nov 2026.

**Key:** 🧑‍🏫 reviewed with the teacher · ✏️ written by Claude, teacher to check · ⬜ not written yet

**Contents:** [Still open](#still-open) · [Overview](#overview) · [Lessons 1–12](#lesson-1-decomposing-problems) · [Deviations from the plan](#deviations-from-the-programme-plan) · [Background](#background)

---

## Still open

### To write
- [ ] Lessons 11 and 12: almost everything (see each lesson's "Plan requires").

### For the teacher to review
- [ ] The Lesson 8–10 drafts.
- [ ] Lesson 9's title, "Image size and storage" (proposed by Claude).

### Questions
- [x] **Lesson 2:** the teacher tests only one or two algorithms, and the We do onward builds on those (teacher, 30 Nov).
- [x] **Lesson 3:** the Sorting Lab's own text no longer starts with "Challenge:" (30 Nov).
- [x] **Exit pass hand-in:** no lesson shows a hand-in line; the teacher says how to hand in (teacher, 2 Dec). It was "Hand in: your workbook." on every lesson (30 Nov), removed because the workbook is optional. This replaced Lesson 2's "your first algorithm and your perfected algorithm", which are both in the workbook.
- [ ] **Lesson 6:** does the Cisco Binary Game open on a school Chromebook without a login?
- [x] **Lessons 5–6:** no physical binary cards (teacher, 1 Dec).
- [x] **Lesson 5:** the plan's "how does an extra bit change the range?" is covered by the workbook's "More bits" questions and exit question 2, with no extra We do step (teacher, 1 Dec).
- [ ] **Lessons 11–12:** neither has a Do now yet. Should they retrieve from the previous lesson, as the others do?

### Later
- [ ] An alternative Lesson 2 using props and a video, for teachers who won't use real food.
- [ ] Lesson 12 still sends students to Techquity's full pages, with its own menus. Fine for now; we could build our own versions later.

---

## Overview

| # | Lesson | Status | Workbook |
|---|---|---|---|
| 1 | Decomposing problems | 🧑‍🏫 Final review done | 2 pages |
| 2 | Exact instructions | 🧑‍🏫 Final review done | 2 pages |
| 3 | Bubble sort | 🧑‍🏫 Final review done | 1 page |
| 4 | Comparing algorithms | 🧑‍🏫 Final review done | 1 page |
| 5 | Binary place value | 🧑‍🏫 Final review done | 1 page |
| 6 | Binary conversion | 🧑‍🏫 Final review done | 1 page |
| 7 | Encoding text | 🧑‍🏫 Final review done | 2 pages |
| 8 | Representing images | ✏️ Drafted | 2 pages |
| 9 | Image size and storage | ✏️ Drafted | 1 page |
| 10 | Hexadecimal colour | ✏️ Drafted | 1 page |
| 11 | How AI learns and makes predictions | ⬜ Links only | none yet |
| 12 | AI-assisted and source-based research | ⬜ Links only | none yet |

---

## Lesson 1: Decomposing problems
**Status:** 🧑‍🏫 final review done, 30 Nov

- **Learning box:** the intention, plus a short explanation of decomposition and why it is useful.
- **Do now:** the class entry routine. Come in quietly, find your seat, get a pencil or pen ready.
- **I do:** break brushing your teeth into parts (steps, what each part achieves, two steps that must be in order).
- **We do:** pairs draw a box for each job in a familiar task, join them, complete "___ must happen before ___ because ___", then swap and follow another pair's flowchart. A Start, Action, Stop diagram sits beside the steps.
- **You do:** draw a flowchart that counts from 1 to 5, then stops. A diagram introduces the diamond as a yes or no check, with No looping back to the action.
- **Challenge:** change the flowchart so it counts to 1000.
- **Exit pass:** two smaller jobs from the task flowchart; the output of one; which job needs that output, and why; how decomposition helps solve the problem.
- **Workbook (2 pages):** brushing your teeth · task flowchart (with a "My task:" line) · counting flowchart with a hint and the Challenge · exit pass.

**Decisions (teacher, 30 Nov)**
- Removed: "Rewrite 'clean your teeth'", "Precise instructions for one job" (workbook), and the step-by-step instructions in You do and the Challenge.
- "Flowchart" is used everywhere, never "task map".
- Flowchart shapes: ovals for start and stop, rectangles for actions, a diamond for a check. No parallelograms.
- "Output" is not explained on the page; it is understandable in context. I do keeps its "Watch" label.
- The task flowchart box has more than one instruction, to match the site.

**Earlier decisions**
- Workbook rules set here: no learning intention strip, no phase labels, no keys, no tick boxes.
- Agreed wording: "This part achieves", "Challenge".

**Curriculum**
- DT-P2 (resolved 19 Nov) is covered across Lessons 1–2:
  - outputs and key steps: task flowcharts, and exit question 2
  - users: pairs follow each other's flowcharts
  - purpose: what each part achieves
  - inputs: jobs that need another job's output (exit question 3).
- Constraints and context are met in the other units.

---

## Lesson 2: Exact instructions
**Status:** 🧑‍🏫 final review done, 30 Nov

- **Learning box:** the intention, plus "An algorithm is a set of precise steps. A computer follows them exactly."
- **Do now:** pairs write an algorithm for the teacher to make a sandwich (5 minutes). This recaps Lesson 1.
- **I do:** the teacher follows **one or two** of the class's algorithms literally. Students find the step that caused each problem, and write it down.
- **We do:** pairs rewrite the sandwich algorithm using what they learned from the demonstration (not necessarily their own), and are encouraged to act it out. They:
  - fix the steps, with one clear action per step
  - leave out details that don't matter
  - replace steps that are the same with one that repeats
  - add a choice if it helps.
- **You do:** watch the teacher test one or two of the perfected algorithms.
- **Challenge:** turn the algorithm into a flowchart, with a diamond for the choice. A diagram shows a choice with two paths, then a check that loops back.
- **Exit pass:** how well the algorithm worked; which change made the biggest difference, and why; what they would still improve.
- **Workbook (2 pages):** our first algorithm · what went wrong? · our perfected algorithm, with "Problem we found when testing" and "How we fixed it" · Challenge · exit pass.

**Decisions (teacher, 30 Nov)**
- You do is watching only.
- Removed: the paper props step (with its "no real food" reminder), and the exit question "Was it a good test? Did your teacher follow the steps exactly?"
- Constraints are inherent in what the teacher provides. They may vary, so the page doesn't specify them.
- The plan's "compare algorithms for the same result" is covered by Lesson 4, where students compare sorting algorithms.

**Earlier decisions**
- A real sandwich for the teacher demo, at the teacher's discretion. Do an allergy check and follow school food rules. (This is a deviation from the plan; see below.)
- Plain language: no IF or REPEAT keywords. "Algorithm" is kept (the teacher's word). The toast game was removed.

**Curriculum**
- **DMI-K4:** the whole arc.
- **DMI-P3:** ⚠️ no longer clearly covered here, since the "Was it a good test?" question was removed. The plan's CS1 row lists it, but its coverage map relies on CS2 (Lessons 3–4), CS5–CS6 and PR2–PR4. Check it when reviewing Lesson 4.
- **DT-K1:** decomposition, abstraction, pattern recognition and algorithms, with evaluation in the exit pass.
- **DT-P2:** Lesson 1, plus users, key steps and constraints here.
- **DT-P5:** design, test, debug and refine. Flowcharts are here and in Lesson 1; trace tables are in Programming.

---

## Lesson 3: Bubble sort
**Status:** 🧑‍🏫 final review done, 30 Nov

- **Learning box (teacher, 30 Nov):** "sort data, to make it easier to search", plus why that is useful. It replaced "trace bubble sort by comparing neighbours and swapping pairs that are in the wrong order".
- **Do now (teacher):** order 42, 17, 88, 5, 63 by swapping two numbers at a time, and count the swaps. The fewest possible is 3. Bubble sort needs 5, which leads into the Challenge and selection sort.
- **I do:** our **Search race**. The same face-down numbers in a jumbled list and in a list in order; count the flips to find a target. List length 10–100. Teaches *why* we sort.
- **We do:** the teacher sorts weights on a real scale, then the class predicts each step of our **Bubble sort demo** (lesson set only, always stops early).
- **You do:** our **Sorting Lab**: lightest to heaviest, with Extra memory.
- **Challenge (teacher):** think of a faster way to sort, and show the teacher or a classmate. Leads into quicksort.
- **Exit pass ✏️:** why keep data in order (one example); the steps bubble sort repeats (names the pattern, for DT-K1 pattern recognition).
- **Workbook (1 page):** My notes (lined) and the exit pass, with five numbered spaces for question 2.

**Decisions**
- All three tools are our own and embedded. Each also opens on its own page.
- The demo's "The same steps repeat" box was removed (teacher, 30 Nov), replacing the 23 Nov decision to keep it. Students work out the pattern as they step through, and put it in their own words in exit question 2.
- Comparison counts are recorded in Lesson 4, so there is no count table here (teacher, 30 Nov).
- The weights' colours are an accepted exception to the brand colours (teacher, 30 Nov).
- The demo now fits phones, and says "Show weights" instead of "Show masses". The Sorting Lab has no instructions on screen (teacher, 1 Dec). Screen readers still get one line on using the keyboard.

---

## Lesson 4: Comparing algorithms
**Status:** 🧑‍🏫 final review done, 30 Nov

- **Learning box:** the intention, plus why needing fewer comparisons is useful.
- **Do now (teacher, 30 Nov):** practise bubble sort, with links to the Bubble sort demo and the Sorting lab. Nothing to write.
- **I do:** our **Selection sort demo**.
- **We do:** our **Quicksort demo** (the first weight of each group is the chosen weight). Count the comparisons.
- **You do:** our **Sorting Lab**. Sort 4 weights each way, write the comparisons, then try 6 and 8 (10 and up are filled in).
- **Challenge:** a fair test on paper (the Sorting Lab can't start in order). "Write 5 numbers that are already in order. Use quicksort on them and count the comparisons. Is it still faster? Why?" Answer: 10 comparisons, the same as selection sort.
- **Exit pass ✏️:** what happened to comparisons with more weights (complexity, in counts); is quicksort always faster than the other algorithms.
- **Workbook (1 page):**
  - Count the comparisons: a row each for bubble, selection and quicksort, with columns for 4, 6, 8, 10, 20, 50 and 100 weights (teacher, 30 Nov). Students fill in selection sort and quicksort for 4, 6 and 8. Pre-filled: bubble sort, the most it can take (6, 15, 28, 45, 190, 1,225, 4,950); selection sort (45, 190, 1,225, 4,950); quicksort's average on jumbled lists (24, 71, 259, 648).
  - Exit pass.

**Decisions**
- Focus (teacher): compare selection sort with quicksort, which is notably faster.
  - Selection sort is still taught, because CS2 names it.
  - Quicksort is watched in the We do (the plan calls it an extension to observe), and tried in the You do and Challenge.
- Complexity is taught as how much more work (comparisons) a sort takes as the list grows. No formal notation (plan: "use counts rather than formal complexity notation").
- Extra memory isn't mentioned on the page; students find it themselves (teacher).
- "The same steps repeat" was removed from both demos (teacher, 30 Nov). They now fit phones and say "Show weights".
- Each section is one or two sentences, and the demos are compact. Collapsible "open demo here" buttons are on hold (teacher).

**Counts for checking**

| Lesson set: 42, 17, 88, 5, 63, 29 | Comparisons | Swaps |
|---|---|---|
| Bubble sort | 14 | 8 |
| Selection sort | 15 | 2 |
| Quicksort | 8 | |

With 10 weights, selection sort always takes 45 comparisons. Quicksort usually takes about 20–30 (24 on average), but 45 on weights already in order.

**Curriculum**
- "Compare algorithms for the same result" (CS1 and CS2): covered, all three sorts end in the same order.
- The plan's CS2 row asks "is the comparison fair?" and "repeat with a different starting order": the Challenge covers this (teacher, 30 Nov). The Challenge is optional.
- DMI-P3 (judging the quality of a test) relies on the same Challenge and on exit question 2.

---

## Lesson 5: Binary place value
**Status:** 🧑‍🏫 final review done, 1 Dec

This lesson is **binary → decimal only**. Decimal → binary starts in Lesson 6.

- **Learning box (1 Dec):** the intention, plus what a bit is and that each place is worth double the one on its right.
- **Do now:** decimal place value, with a small space in the workbook.
- **I do, We do (one box):** our **Binary cards** tool (3–8 cards, click to show or hide, binary and decimal shown). Worked example: 0 0 1 0 1 = 5.
- **You do:** the workbook page. 12 binary numbers to turn into decimal (3–31), then "More bits".
- **Challenge:** Binary Boxing.
- **Exit pass:** 11001 = 25; why one more bit stores bigger numbers.
- **Workbook:** 1 page.

**Decisions (teacher, 1 Dec):** no physical binary cards. Binary Boxing stays inside the page, scaled so it doesn't scroll. The page's You do doesn't mention the "More bits" questions.

---

## Lesson 6: Binary conversion
**Status:** 🧑‍🏫 final review done, 1 Dec

**Intention:** convert decimal numbers into binary, and check by converting back. The learning box also says that 8 bits make a byte, which can store 0 to 255.

- **Do now:** none. It was redundant for this lesson (teacher, 1 Dec).
- **I do, We do (one box):** our **Decimal to binary demo**. The demo:
  - has 8 places (0–255): type a number or pick a random one
  - steps through "does it fit? write 1 and take it away / write 0"
  - checks by adding the place values marked 1.
- **You do:** the Cisco Binary Game, embedded.
- **Challenge:** none.
- **Binary test (the exit pass, retitled by the teacher 1 Dec):** 8 questions. Students can use a calculator. Answers:
  1. 00001001
  2. 10010110
  3. 51
  4. 197
  5. 7
  6. 255
  7. 300 is more than 255, so it can't be stored in 8 bits (use more bits)
  8. bigger numbers need more place values.
- **Workbook (1 page):** the binary test.

**Decisions (teacher, 1 Dec):** "The same steps repeat" stays in the demo, as it is the only written method. No Challenge. The plan's "revisit without the model" is covered by test questions 3 and 4.

**Checks:** all Lesson 5–6 workbook answers were checked by code. The demo was tested on 36 numbers, including 0, 128 and 255.

**Curriculum (Lessons 5–6):** the plan's CS3 row, plus the parts of DT-K2 (bits limit the range a number can be stored in) and DT-P3 (use and interpret numbers in binary) that belong here.

---

## Lesson 7: Encoding text
**Status:** 🧑‍🏫 final review done, 1 Dec

- **Learning box:** "use a shared character code to show text as numbers", plus what a character code is and that it is a shared agreement, not a secret code.
- **Do now (teacher):** the Cisco Binary Game from Lesson 6.
- **I do:** the teacher introduces ASCII, a code computers use for text.
- **We do:** our **Character codes** tool.
- **You do:** convert a short message (up to 8 characters) to binary, swap and decode, then check with our **Binary to text converter** (it opens empty).
- **Challenge:** how many different characters can 8 bits store? Answer: 256.
- **Exit pass:** write Hi in binary (01001000 01101001); why every computer must use the same codes.
- **Workbook (2 facing pages):** an ASCII table (95 characters, decimal and binary) · my message · my classmate's message (a short space for the letters) · exit pass.

**Decisions (teacher, 1 Dec)**
- "Explain why ASCII cannot show every name" was removed from the intention. The place names with macrons idea is not used.
- Techquity's binary refresh is no longer used, so the page has no Techquity credit.
- The Caesar cipher is not taught (a deviation from the plan; see below). "Not a secret code" covers the idea behind it.

---

## Lesson 8: Representing images
**Status:** ✏️ drafted 27 Nov

- **Do now:** guess a zoomed-in picture.
- **I do:** the Pixel Viewer (CS Field Guide; desktop or projector), with four key points: pixels, numbers, 1 bit for black and white, rows of bits.
- **We do:** decode a mystery picture (a house) with our **Pixel grid**. The tool lets you click or drag to paint, shows the binary for each row, draws from typed binary, goes from 4×4 to 16×16, can hide the picture, and counts the bits.
- **You do:** draw an 8×8 picture and write its binary. Swap and draw a classmate's, then check with the Pixel grid.
- **Challenge:** run-length counting ("2 white, 4 black, 2 white").
- **Exit pass:** shade 00111100; why does a black-and-white pixel need only 1 bit?
- **Workbook:** 2 pages.

**Curriculum:** DT-P3, DT-K2.

---

## Lesson 9: Image size and storage
**Status:** ✏️ drafted 27 Nov · title to confirm

- **Do now:** bits recap.
- **I do:** our **Same picture, different sizes** tool (smiley, heart or K, at 4×4 to 64×64, each with pixels, bits and bytes), with four key points.
- **We do:** fill in the 4×4 and 8×8 table rows together. What's the smallest size you can still recognise?
- **You do:** finish the table (16×16, 32×32). Choose a size for an app icon and for a poster (DMI-P2 design choice).
- **Challenge:** a 4000×3000 phone photo in black and white. Answer: 12,000,000 bits = 1,500,000 bytes.
- **Exit pass:** doubling the width and height gives 4 times the bits; one reason each for fewer and more pixels.
- **Workbook:** 1 page.

**Curriculum:** DT-K2, DMI-K3, DMI-P2.

---

## Lesson 10: Hexadecimal colour
**Status:** ✏️ drafted 27 Nov

- **Do now (teacher):** students find and save a picture and load it into the Pixel Viewer.
- **I do:** our **Colour mixer**, with four key points. These include that a colour pixel stores three amounts, so it needs more storage (DT-K2). The mixer:
  - has red, green and blue sliders
  - shows the #RRGGBB code, with each pair described as none, a little, about half, a lot or full
  - shows the colour for a typed code
  - can hide the colour, for predictions.
- **We do:** predict #00FF00, #808080 and #800000.
- **You do:** predict six codes, then make a colour (the plan's "explain an RGB colour"). Answers: #FFFF00 yellow · #00FFFF light blue · #FF00FF pink or purple · #000000 black · #FFFFFF white · #FF8000 orange.
- **Challenge:** colour code games (Hexcodle, Colour Guess).
- **Exit pass:** #0000FF; why colour pixels need more storage; why school navy #202657 is dark blue.
- **Workbook:** 1 page.

**Decisions (teacher):** intuition for colour codes only, **no hexadecimal maths**.

**Curriculum:** DT-P3, DT-K2.

---

## Lesson 11: How AI learns and makes predictions
**Status:** ⬜ links only

- **We do:** Quick, Draw! link.
- **You do:** Teachable Machine link, with a safety note (classroom objects, not faces; no names or personal photos).
- Everything else ⬜.

**Plan requires (CS5):** a **before/after results table** comparing limited data with improved data, and testing new angles or lighting.

---

## Lesson 12: AI-assisted and source-based research
**Status:** ⬜ links only

- **I do:** the AI traffic light link (Techquity), with a safety note (no personal information; say when you've used AI).
- Everything else ⬜.

**Plan requires (CS6):**
- the existing research worksheet
- comparing an earlier practice with a current one
- intended and unintended impacts on people, places and environments
- a reasoned recommendation about AI use.

---

## Deviations from the programme plan
Deliberate changes. Update the plan wording after the pilot.

1. **Lesson 2 uses a real sandwich** for the teacher demo, at the teacher's discretion. The plan's CS1 row says "without preparing food".
2. **The Caesar cipher is not taught** (26 Nov). The plan's CS4 row says to "distinguish character encoding from a Caesar cipher". Students may not know the cipher, and it costs lesson time. The idea behind it can still be said in one sentence without naming the cipher: a character code is a shared, public agreement, not a way to hide a message.
3. **No separate lesson on text, number and true/false values** (27 Nov). Numbers and true/false are covered by binary (Lessons 5–6: a bit is 1 or 0), and text by ASCII (Lesson 7). Programming Lesson 3 (`str`, `int`, `bool`) reinforces. The planned lesson lacked focus, so Lessons 8–10 became images, image size, and colour.

---

## Background

**Coverage (agreed 19 Nov):** judged by concept, not by wording. A curriculum element is met when its idea is taught, even if its exact words don't appear.

**The plan's CS4 requirements** are all drafted:
- pixels, and the same image at different sizes: Lessons 8–9
- RGB and hexadecimal colour: Lesson 10
- the effect on storage or display: Lesson 9, plus the colour storage point in Lesson 10.

**Learning intentions:** from Techquity's lesson pages or unit plan, reworded for students.
- Lesson 4's second half ("compare… by counting comparisons") is from the programme plan.
- Techquity's single image-size intention was split between Lessons 9 and 10.

**Sources:** Techquity material is paraphrased, never copied, and credited on the page. Lessons 3, 4, 6 and 9 no longer use Techquity, because their tools are our own.

**Page layout (teacher, 1 Dec):** lesson boxes fill the page width, text lines keep their length, and outside games and videos are capped and centred.

**Workbook:** one A4 PDF for the unit (`cs-workbook.pdf`, made by `tools/make_workbook.py`), 16 pages as of 27 Nov.
- Order: the cover, the lesson pages in lesson order, then Notes pages.
- A two-page lesson always starts on a left page.
- Lesson pages link to the workbook.
- No section letters and no page references anywhere. Every page except the cover has a faint page number.

**Techquity's own errors** (to tell teachers):
- Its Lessons 7 and 8 have swapped labels.
- Its Lesson 7 resource link points to the quicksort document.
- Its Lesson 10 page is titled "CS Lesson 5".
