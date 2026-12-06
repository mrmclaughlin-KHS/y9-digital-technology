import { createEditor } from "./editor.js";
import { Runner } from "./runner.js";
import { Terminal } from "./terminal.js";
import { DebuggerView } from "./debugger.js";

// KHS changes to Steve Rodkiss's original (CC0): exercises come in sets (?set=errors loads sets/errors.json),
// a Check button runs each exercise's tests, the hint stays hidden until asked for, and light is the default.

const DEFAULT_CODE = `# Choose an exercise from the list.
`;

const params = new URLSearchParams(location.search);
const setName = /^[a-z0-9-]+$/.test(params.get("set") || "") ? params.get("set") : "errors";

async function loadExercises() {
  try {
    const res = await fetch(`sets/${setName}.json`, { cache: "no-cache" });
    if (!res.ok) throw new Error(res.status);
    return await res.json();
  } catch (err) {
    console.error("Could not load exercises:", err);
    return {};
  }
}

const $ = (id) => document.getElementById(id);
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* storage blocked in iframe */ } },
  remove(k) { try { localStorage.removeItem(k); } catch { /* storage blocked in iframe */ } },
};

let theme = params.get("theme") || store.get("theme") || "light";
let fontSize = Number(store.get("fontSize")) || 16;
document.documentElement.dataset.theme = theme;

const term = new Terminal($("terminal"));
let current = null; // { key, title, instructions, code, hint, tests }
let busy = false;
let pythonReady = false;

const runner = new Runner({
  onOutput: (text, stream) => term.write(text, stream),
  onReady: () => { pythonReady = true; updateUi(); },
});

const editor = await createEditor($("editor"), {
  code: DEFAULT_CODE,
  theme,
  fontSize,
});
const dbg = new DebuggerView(editor);
const errorMarks = editor.createDecorationsCollection();

function updateUi() {
  $("btn-run").disabled = $("btn-debug").disabled = busy || !pythonReady;
  $("btn-check").disabled = busy || !pythonReady || !current?.tests?.length;
  $("btn-stop").disabled = !busy;
  $("status").textContent = busy ? "Running…" : pythonReady ? "Ready" : "Loading Python…";
}

function showTab(name) {
  for (const t of ["output", "debugger", "check"]) {
    $("tab-" + t).classList.toggle("active", t === name);
    $("panel-" + t).classList.toggle("hidden", t !== name);
  }
  dbg.setActive(name === "debugger");
}

function markError(line) {
  if (!line) return;
  errorMarks.set([{
    range: new window.monaco.Range(line, 1, line, 1),
    options: { isWholeLine: true, className: "error-line" },
  }]);
}

async function execute(debug) {
  if (busy || !pythonReady) return;
  busy = true;
  updateUi();
  dbg.clear();
  errorMarks.clear();
  showTab("output");
  const code = editor.getValue();
  const inputs = [];

  try {
    for (;;) {
      term.clear();
      const result = await runner.run(code, inputs, debug);
      if (result.needInput) {
        const answer = await term.readLine();
        if (answer === null) throw new Error("stopped");
        inputs.push(answer);
        continue;
      }
      markError(result.errorLine);
      if (debug) {
        dbg.load(code, result);
        showTab("debugger");
      }
      break;
    }
  } catch (err) {
    if (err.message === "stopped") term.write("\n[Program stopped]\n", "info");
    else term.write("\n" + err.message + "\n", "stderr");
  } finally {
    busy = false;
    updateUi();
  }
}

/** Runs the exercise's tests on the student's code and shows a card for each one. */
async function check() {
  if (busy || !pythonReady || !current?.tests?.length) return;
  busy = true;
  updateUi();
  dbg.clear();
  errorMarks.clear();
  const box = $("check-results");
  box.textContent = "";
  showTab("check");
  const el = (tag, cls, text) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  };
  try {
    const res = await runner.check(editor.getValue(), current.tests);
    if (res.error) {
      markError(res.errorLine);
      box.append(el("div", "test-summary fail", "Python can't run this yet. Fix the error first."),
                 el("pre", "test-detail stderr", res.error));
      return;
    }
    const passed = res.results.filter((r) => r.passed).length;
    const all = passed === res.results.length;
    box.append(el("div", "test-summary " + (all ? "pass" : "fail"),
      all ? "✔ Fixed! It passed every test." : res.results.length === 1 ? "Not fixed yet. Keep going."
        : `${passed} of ${res.results.length} tests passed. Keep going.`));
    res.results.forEach((r, i) => {
      const t = current.tests[i];
      const card = el("div", "test-card " + (r.passed ? "pass" : "fail"));
      const head = el("div", "test-head", `Test ${i + 1}`);
      if (t.inputs?.length) head.append(el("span", "test-inputs", "Typed in: " + t.inputs.join(", ")));
      head.append(el("span", "", r.passed ? "✔ Passed" : "✘ Not yet"));
      card.append(head);
      if (!r.passed) {
        const want = [].concat(t.expect ?? []).join("\n");
        if (want) card.append(el("p", "test-label", "It should print:"), el("pre", "test-detail", want));
        card.append(el("p", "test-label", "Your program printed:"), el("pre", "test-detail", r.output || "(nothing)"));
        if (r.reason && !r.reason.startsWith("The output")) card.append(el("pre", "test-detail stderr", r.reason));
      }
      box.append(card);
    });
  } catch (err) {
    if (err.message === "stopped") box.append(el("p", "test-label", "Check stopped."));
    else box.append(el("pre", "test-detail stderr", err.message));
  } finally {
    busy = false;
    updateUi();
  }
}

function stop() {
  if (!busy) return;
  pythonReady = false; // the worker restarts; onReady re-enables the buttons
  term.cancelInput();
  runner.stop();
}

$("btn-run").onclick = () => execute(false);
$("btn-debug").onclick = () => execute(true);
$("btn-check").onclick = check;
$("btn-stop").onclick = stop;
$("btn-clear").onclick = () => { term.clear(); $("check-results").textContent = ""; };
$("tab-output").onclick = () => showTab("output");
$("tab-debugger").onclick = () => showTab("debugger");
$("tab-check").onclick = () => showTab("check");
$("btn-hint").onclick = () => {
  $("exercise-hint").classList.remove("hidden");
  $("btn-hint").classList.add("hidden");
};

editor.addCommand(window.monaco.KeyMod.CtrlCmd | window.monaco.KeyCode.Enter, () => execute(false));

// Code is saved per exercise (keyed by set and exercise); unchanged starter code isn't stored,
// so later edits to an exercise's starter code still reach students.
const codeKey = (c) => (c ? `code:${setName}:${c.key}` : "code");
editor.onDidChangeModelContent(() => {
  const code = editor.getValue();
  if (current && code === current.code) store.remove(codeKey(current));
  else store.set(codeKey(current), code);
  errorMarks.clear();
});

const select = $("examples");
const exercises = await loadExercises();
const keys = Object.keys(exercises);
keys.forEach((k) => select.add(new Option(exercises[k].title || k, k)));

function showExercise(key, updateUrl = true) {
  const exercise = exercises[key];
  if (!exercise) return;
  current = { key, ...exercise };
  select.value = key;
  store.set("exercise:" + setName, key);

  $("exercise-title").textContent = exercise.title || key;
  $("exercise-instructions").textContent = exercise.instructions || "";
  $("exercise-hint").textContent = exercise.hint ? "💡 Hint: " + exercise.hint : "";
  $("exercise-hint").classList.add("hidden");
  $("btn-hint").classList.toggle("hidden", !exercise.hint);
  document.title = (exercise.title || key) + " | Python debugging tool";

  editor.setValue(store.get(codeKey(current)) ?? exercise.code ?? DEFAULT_CODE);
  dbg.clear();
  errorMarks.clear();
  term.clear();
  $("check-results").textContent = "";
  showTab("output");
  updateUi();

  if (updateUrl) {
    const url = new URL(location.href);
    url.searchParams.set("exercise", key);
    history.replaceState(null, "", url);
  }
}

// The ?exercise= URL parameter wins; otherwise fall back to the last exercise viewed in this set, then the first one.
const initial =
  (params.get("exercise") && exercises[params.get("exercise")] ? params.get("exercise") : null) ??
  (exercises[store.get("exercise:" + setName)] ? store.get("exercise:" + setName) : null) ??
  keys[0] ??
  null;

select.onchange = () => showExercise(select.value);
$("btn-reset").onclick = () => {
  if (!current) return;
  if (confirm("Start this exercise again? Your code for it will be replaced.")) editor.setValue(current.code);
};

if (initial) {
  showExercise(initial, false);
} else {
  $("exercise-title").textContent = "Unable to load exercises";
  $("exercise-instructions").textContent = `sets/${setName}.json could not be loaded.`;
  $("status").textContent = "Error loading exercises.";
}

function setFont(size) {
  fontSize = Math.max(10, Math.min(32, size));
  editor.updateOptions({ fontSize });
  store.set("fontSize", fontSize);
}
$("btn-font-up").onclick = () => setFont(fontSize + 2);
$("btn-font-down").onclick = () => setFont(fontSize - 2);
$("btn-theme").onclick = () => {
  theme = theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = theme;
  window.monaco.editor.setTheme(theme === "light" ? "vs" : "vs-dark");
  store.set("theme", theme);
};

updateUi();
