# Programming: unit structure

Agreed with the teacher, 1 Dec 2026. Modelled on the structure of Techquity's Y9 Programming page (techquity.co.nz): watch, work through some together, practise at your own pace, check.

| Section | Lessons | Plan row it mainly covers |
|---|---|---|
| Reading code | 1–2 | PR1 |
| Tracing code | 3–4 | PR2 |
| Debugging code | 5–6 | PR3 |
| Writing code | 7–9 | PR3 into PR4 |
| Code for humans | 10–12 | PR4 |

## Decisions (teacher, 1 Dec)
- 12 lessons, grouped under the five headings on the unit page. Each lesson keeps its usual structure.
- Build our own tools rather than embedding Techquity's.
- The final program is to be decided later.
- Lessons 3–4 are about tracing (teacher, 3 Dec): Lesson 3 variables and if statements (video to 5:55), Lesson 4 loops (the rest). Each is one round: video, trace together, trace on your own in Techquity's Python Trace Table Studio or the workbook. Workbook tables leave the line numbers for students to fill in, with spare rows where there's space. Lesson 3's old input/output and types content is parked below.
- Lesson 1 has no Do now, because it starts a new topic (teacher, 2 Dec).
- For now, use Techquity's Python editor. How our own tools run Python is to be decided later.
- Lessons 5–6 are about debugging (teacher, 3 Dec): Lesson 5 error messages, syntax errors and misspelt names (video to 4:15), Lesson 6 logic errors (the rest). They use our own copy of Steve Rodkiss's Python debugging tool (CC0), inside the site at `interactives/python-debug/`, with our own two exercise sets (`sets/errors.json` and `sets/logic.json`, drafts to check) and a Check button that tests each fix. It loads Pyodide and its editor from the internet: an agreed exception to "no outside libraries". No workbook pages for Lessons 5–6: they're done in the tool (teacher, 3 Dec).
- Lessons 5–6 page layout (teacher, 3 Dec): the We do is a short spot-the-error quiz run with the teacher, laid out like Lessons 1–2 (three programs, the first three in the tool's set). The You do is the tool alone, at full size, with no instructions.
- Build the code quiz first (built 1 Dec). It uses Techquity's four reading quizzes: sets 1 (variables and arithmetic) and 2 (if statements, sorted by topic from Techquity's sets 1 and 2, teacher 2 Dec) in Lesson 1's You do, sets 3 (while loops) and 4 (for loops, sorted by topic, teacher 2 Dec) in Lesson 2's. Lessons 1 and 2 each run as two rounds, one per quiz. Quizzes are not Do nows (teacher, 2 Dec).
- Lesson 3's workbook pages (teacher, 3 Dec): one exercise per row, with its code on the left and its trace table on the right. Lesson 4 still has two exercises side by side: its loop tables are too long for the new layout to fit in two sides (to decide).

## Deviation from the programme plan
The plan gives PR1 Lessons 1–3, PR2 4–6, PR3 7–9 and PR4 10–12. The timing here is different, but nothing is to be dropped. Update the plan after the pilot.

## To place in a section (the plan requires them)
- [ ] A reusable function: traced, then written (PR2–PR4). Not in the tracing lessons (teacher, 3 Dec): the trace table tool can't run functions.
- [ ] Flowcharts or pseudocode linked to Python (PR2). Not placed yet: Lesson 3's flowchart Challenge was removed (teacher, 3 Dec).
- [ ] Comparing a trace with what the program really outputs (PR2). Mock-up: Lesson 6, stepping through with the tool's debugger to find where a value goes wrong (to confirm).
- [ ] Checking that a fix didn't break another case (PR3). Mock-up: Lesson 6, where programs run several cases (such as ages 17, 18 and 25) and Check tests them (to confirm).
- [ ] Debugging a program with input and a reusable function (PR3). Lesson 6's Challenge, Double it and Ticket cost (teacher, 3 Dec: keep as the Challenge, though input and functions aren't taught before Lesson 6).
- [ ] A stated user and purpose, partner testing, and limitations before sharing (PR4)
- [ ] Indentation and meaningful names (PR1)
- [ ] A vocabulary list, and safe saving and backup (PR1)
- [ ] Text, number and Boolean types, and input/output (PR1; currently in Lesson 3)

## Open
- [ ] The mock-ups in Lessons 1–3 were written for the old structure, so Lesson 3 now sits under Tracing code.
- [ ] The plan codes in the Programming lesson files still follow the old timing.
- [ ] The quiz explanations use some harder words (such as concatenate, iteration and accumulator). Simplify them?
- [ ] Check the credits: the quizzes are now credited to Techquity, and the slides and teacher notes to a KHS teacher.
- [x] How our own tools run Python: Pyodide (real Python in the browser), as in the debugging tool (teacher, 3 Dec).
- [x] **Programming workbook** (teacher, 2 Dec): set up like the Computer Science one, with a cover and pages for Lessons 1–2 (8 pages with Notes). Each has the predict and check programs, its two quizzes (multichoice) and the exit pass. Lessons 3–12 get pages as they're written.
- [ ] Licensing and credits for the whole site, to do later (teacher, 2 Dec). The quizzes' credit and licence (CC BY-NC-SA 4.0, which asks for credit and for changes to be noted) are kept in `quizzes/*.json`, but not shown for now.
- [ ] Lessons 2 and 3 need a Do now, because theirs were quizzes.
- [ ] The course must run with or without the workbook (teacher, 2 Dec). The hand-in line is removed from every lesson (2 Dec). Still to check: the Computer Science tasks that need the workbook, Lessons 5, 8, 9 and 10.

## Parked: the old Lesson 3 mock-up (teacher, 3 Dec: come back to it)
Input, the three data types and Run-Investigate-Modify. The plan needs these (PR1), so they still need a place.
- **I do:** Watch your teacher run programs that ask the user for input. Notice the three types of data: text (str), whole numbers (int) and True or False (bool).
  ```
  name = input("What is your name? ")
  print("Kia ora " + name)
  ```
  ```
  age = int(input("How old are you? "))
  print(age > 13)
  ```
- **We do:** Work through this program together: predict, run, investigate, then change it.
  - Predict: what will it output if the user types 15?
  - Run it and check.
  - Investigate: what happens if the user types 12? What does int() do?
  - Change it so it prints a different message for younger users.
  ```
  age = int(input("How old are you? "))
  if age >= 13:
      print("You can join the club.")
  ```
- **You do:** Write a program that asks for a number and prints double that number. Test it with three different numbers.
- **Challenge:** Change your program so it keeps asking for numbers until the user types 0.
- **Exit pass:** A user types 5 into x = input("Number? "). What does print(x + x) output, and why? / Is True text, a number or a Boolean?
