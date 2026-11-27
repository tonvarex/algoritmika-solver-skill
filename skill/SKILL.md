---
name: algoritmika-solver-skill
description: Work through Algoritmika course modules, lessons, and exercises at learn.algoritmika.su using computer use. Use when the user asks to inspect course progress, help solve a specific exercise, or complete an authorized portion of the course in the browser.
---

# Algoritmika Course Solver

Use the visible course interface at `https://learn.algoritmika.su/course`. Treat the user's requested module, lesson, or exercise as the scope. For help-only requests, explain the solution or coach the learner. Enter and submit solutions when the request authorizes completing exercises on the user's behalf.

## Быстрый старт

Откройте [Алгоритмику](https://learn.algoritmika.su/course), войдите в аккаунт и укажите агенту нужный модуль, урок или задание. Примеры запросов приведены ниже.

- “Check my progress in Module 2.”
- “Explain how to solve the current exercise.”
- “Complete and submit the exercises in this lesson.”

## Connect to the course

1. Inspect the computer-use inventory for an existing Algoritmika tab. Reuse the signed-in tab if available. Otherwise open the course URL in the requested browser or an available browser.
2. Follow the active computer-use tool's initialization and control guidance. With browser computer use, read snapshots for UI labels and use screenshots for editors, previews, and canvas elements that lack accessible names. With the Windows computer-use skill, follow its target-window and fresh-observation workflow. Ground each action in the latest state.
3. If the site requires manual sign-in, use the available takeover workflow and wait for the user to return control. Resume from the visible course page.

Use computer use to read the course and operate its normal controls. For the timed balloon game, use the [Windows balloon helper](references/exercise-workflows.md#balloon-keyboard-game) when the user has authorized autonomous play. Keep credentials, session information, and unrelated account details out of the skill and progress reports.

On Windows, select an existing tab surfaced by the browser computer-use tool when possible. A native Chrome window may appear in the app inventory even when Computer Use cannot establish its current URL. If the tool explicitly stops computer use for URL verification, stop UI actions for that turn and report the reason. In a later turn, start from a directly targetable course tab or open the course in an available browser surface.

If a Windows observation shows a minimized browser or unavailable input geometry, use the documented native window activation workflow when available. Refresh the selected window and observe it again before clicking. Follow any explicit tool stop immediately.

## Work through the requested scope

1. From the course overview, locate the requested module by its visible title or number. Record the visible lesson order and completion states. If the labels are ambiguous, inspect the surrounding headings before selecting a module.
2. Start at the first unfinished item in scope. Open each relevant lesson and capture the task statement, examples, any provided assets or starter state, and the available actions. Check for additional tasks, subtasks, screenshots, or constraints below the fold or in secondary panels.
3. Read the current activity's full prompt and observe its controls. Use [Exercise workflows](references/exercise-workflows.md) for the lesson viewer, question cards, Python editor, and teacher-reviewed projects.
4. After a check, look for an accepted state such as `Моё правильное решение`. Check the attempt indicator before retrying. If the page changes unexpectedly, verify the active level and the latest recorded progress before submitting again.
5. Record the outcome against the item in the overview. Continue through remaining required items in the requested scope. If a prerequisite or unavailable resource blocks one item, record its exact visible state and finish any independent items in scope.

## Keep progress across interruptions

- During a multi-lesson run, retain a compact checkpoint after each credited activity and before switching lessons. Record the current lesson and ordinary or star link, the active level, the last site confirmation, and the next action. If an interruption followed a check or submission click, mark its result as unknown until you can observe it again.
- When delegating, use one browser operator at a time. Have that agent send the checkpoint to the lead agent at the end of each lesson and immediately if a tool prompt, stop, or unexpected end interrupts work. The lead agent owns the remaining course scope and re-dispatches the worker or takes over in a permitted session after the pause is cleared. Report partial progress as partial.
- If Computer Use asks for presence or returns a takeover prompt, surface the required action promptly and follow the tool's waiting protocol. Once the user returns control, reacquire the same course tab, inspect the current activity, and resume. If the user advanced manually, use the live progress and continue from the first unfinished activity.
- An explicit stop such as physical Escape ends UI input for that turn. Preserve the checkpoint, tell the user where the run stopped, and wait for fresh user direction before resuming in a new turn. Recovery of a stale window or session is appropriate only while the tool still permits input. Follow the [Windows recovery steps](references/exercise-workflows.md#windows-input-recovery) when applicable.

## Verify completion

- A successful local run or preview establishes that the attempt ran. Use the site's accepted result or recorded completion as evidence of credit.
- Track a project awaiting teacher review as submitted and pending. An overview checkmark can appear before the review is complete.
- Return to the overview after the last task and compare the final state against the initial lesson inventory. Verify the module-level status if shown and inspect any lesson with an ambiguous status. If the site requests a final submission in scope, complete it and verify the recorded result.
- In Module 2's `Подведение итогов модуля`, a partially completed tile showed a fraction. After all ten circles turned green, the tile no longer displayed the fraction. Check the individual circles when an overview tile has no counter and its status is uncertain.
- Report the module or lesson name, the verified status or count, and any outstanding item with its visible reason. Use the user's language for the report.

## Confirmed course layout

In the grade 7 Python course, Module 2 is labeled `Основы языка Python` and lists 11 lessons. A lesson can show several separate progress counters for its task links. Track each link and its `completed/total` count, and inspect the lesson when the overview provides no counter.

In `Переменные в Python`, the first task link reopened at the introductory PDF even after six steps had been credited. Use the course's available navigation to reach the next unfinished step. Preserve completed answers and distinguish the active circle from completed circles using the current page and accepted state.

When the lesson row shows an ordinary link and a star link, track them independently. In Module 2, the Lesson 9 star track (`Решение задач на ветвление`) and the Lesson 10 project both displayed the `Создай собственного чат-бота!` prompt. Confirm the requested lesson, link, and task URL before reusing a prior completion status. Verify the new result on the exact activity before returning to the overview. Follow enabled course navigation and record an unavailable next activity if the UI leaves it locked.
