# Python debugging tool

Students fix broken Python programs, run them, step through them with the debugger, and press **Check** to test their fix. It runs real Python in the browser (Pyodide). Nothing is sent anywhere: a student's code is saved only in their own browser.

It's our copy of Steve Rodkiss's [Python Debug Exercises](https://github.com/SteveRodkiss/Python-Embed-Debug) (public domain, CC0: see `LICENSE.md`), copied 3 Dec 2026.

## Exercise sets
Each set is one file in `sets/`. The link chooses the set:

- `index.html?set=errors`: mistakes that give an error message, syntax errors and name errors (Programming Lesson 5)
- `index.html?set=logic`: logic errors (Programming Lesson 6)

Add `&exercise=<key>` to open one exercise first.

Each exercise in a set file has:

| Field | What it is |
|---|---|
| `title` | Its name in the list. Lesson pages use this name. |
| `instructions` | What to do, and what the program should print. |
| `code` | The broken program. |
| `hint` | Hidden until the student presses Show hint. |
| `tests` | What Check tests. Each test has `expect` (what the output must contain, in order), and can have `reject` (what it must not contain) and `inputs` (what to type in when it asks). Check ignores capitals, punctuation and spacing. |

## What we changed from the original
- Exercises come in sets, our own (the original's 40 exercises are not included).
- A **Check** button and tab run each exercise's tests.
- The hint stays hidden until asked for.
- Light mode by default, in KHS colours.
- The toolbar wraps on phones.

## Outside pieces
It loads the Python engine (Pyodide) and the code editor (Monaco) from jsDelivr, so it needs the internet. This is an agreed exception to the site's "no outside libraries" rule (teacher, 3 Dec 2026), because real Python needs it.
