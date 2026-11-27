# Exercise Workflows

The viewer and checked question-card workflows below were exercised in Module 2. Verify navigation and grading against the UI where you are working.

## Lesson material

- The PDF viewer's toolbar, page arrows, and thumbnails turn pages inside the material. The yellow course-level `Далее` button below the viewer advances to the first question.
- Verify the new prompt after navigation. When both a PDF slide and a question contain sample code, solve using the question's own code. Similar examples can start with different values or repeat a statement a different number of times.

## Question cards

- Read the current prompt, including images, and determine how many choices or fields it requires. In a multi-select card, select all intended options before grading. Inspect code and similar-looking symbols at readable zoom when needed. Some cards show an attempt limit such as `1/2`. On a branching card, resetting the layout left the attempt indicator at `2/2`. Confirm every answer and that all interactions registered before checking.
- The green check on the right of the card grades the response. On accepted cards, the label `Часть 1. Моё правильное решение` appeared with a green check. Then the right-edge purple arrow advanced to the following activity. Verify that the prompt changed before acting again.
- In the final review, use the card's top-right green check after filling each answer, including after dragging tiles or typing into blanks. The review displayed `Твои ответы приняты! Можно двигаться дальше`. Advancing with the right-edge arrow before checking left two items uncredited. Reopen uncredited items and check them before using the overview to confirm the result.
- For category sorting, drag each tile into the intended box. If a box has separate slots, use a free slot for each additional tile. Observe the new tile positions and the remaining tiles after every move. Check both category memberships before grading. Accepted drop zones can turn green.
- For line matching, select the radio control on the left, then the corresponding radio control on the right. Verify the line and repeat for each pair. After the green check grades the matches, accepted lines can turn green and the card can display `Моё правильное решение`.
- For branching diagrams, trace the arrows through the decision diamonds. A second decision on just one branch is nested, while two decisions reached in sequence are sequential. In Python snippets, use indentation and the alignment of `elif` or `else` to identify which condition owns the branch.
- For a value table, focus the blank cell and enter the value requested for that column or row. Reinspect the prompt after focusing it if the code graphic was initially absent. Trace the code from top to bottom and enter each variable's final value. Accepted fields can turn green.
- For operator blanks, inspect which individual fields the checker accepted. The Unicode minus `−` (U+2212) in a diagram can look like the ASCII hyphen `-` required in Python source. Read whether the prompt expects mathematical notation or Python operators. On one card, the final token stayed red after both attempts, even though the revealed `Правильное решение` looked similar. Check the learner's result message and progress circle. A displayed answer key can appear after a failed attempt.

## Python editor

1. Read the prompt and `Задачи с автоматической проверкой` requirements on the right. Preserve existing names, output, and starter code the prompt expects. Match the requested output exactly, including punctuation. In the menu exercise, the fallback branch ran correctly, but the checker passed only after the printed message matched the prompt verbatim. Focus the editable surface or the accessible `Editor content` control. Use a deliberate insertion or selection and inspect the result. A whole-field set-value action prepended text in an observed exercise, and `Ctrl+Enter` inserted a blank line.
2. If the execution controls are hidden, find the **short white vertical handle** on the **purple divider between the left code editor and the right task pane**, roughly halfway down the divider. Click the handle and take a fresh screenshot. The toolbar for the learner's program should appear along the top of the opened pane, immediately to the right of the editor toolbar.
3. Click **`Запустить`**, the purple play triangle in that top execution toolbar. Inspect the console. If the code calls `input()`, focus the `>>>` input and supply a sample value. For an `if`/`else` task, try both branches when possible and compare the exact output to the prompt. The play triangle inside the right-hand instruction card runs the demonstration. The editor's bug button opens `Переменные`, and its save button opens a module-name dialog.
4. Use **`Проверить`**, the purple checkmark at the far right of the execution toolbar. On a verified `input()` exercise, the checker started a fresh run and waited for input. Enter the value at that prompt, wait for the run to finish, and use `Проверить` again if the checker still awaits grading. In verified Module 2 activities, acceptance showed checked criteria, a message such as `Всё верно!`, or a green activity circle, and revealed `Следующий уровень`. Confirm the result before advancing.
5. If the console run finishes and the result is hard to see, inspect the right pane before checking again. In the integer-input task, dragging the visible purple divider left widened the right pane and revealed a green pass banner and `Следующий уровень` that were already present.

This sequence was verified on the star activity for `Ветвление в Python`.

## Teacher-reviewed projects

- Read the project prompt and its review checklist before editing. In the Module 2 chatbot project, the checklist included planning the dialogue and flowchart and using at least three branches. Trace representative input paths against the rubric before checking off each applicable requirement.
- Once all five checklist boxes were checked, the `Отправить задачи на проверку` button appeared. After the authorized submission, the page showed `Задачи на проверке у преподавателя` and offered `Следующий уровень`. Verify the banner text on the exact activity. Record it as awaiting teacher review even if the overview already shows a checkmark. Continue through independently available activities within scope.
- `Пропустить уровень и попросить помощи учителя` requests help from the teacher. Use the normal project submission control for handing in completed work.

## Reflection

- A lesson can end with a rating or mood slider. Use the learner's supplied value on the displayed scale. Choose the explicitly authorized equivalent if the scale differs. After selecting, click the enabled check icon and wait for `Ответ принят`. A green check icon can mean the response is ready to submit. If no value has been supplied, continue with any independently available exercises.

## Balloon keyboard game

The game says `Нажимай на клавиши, чтобы не дать руке лопнуть шарики`. The right letter is outlined in color on the on-screen keyboard, and a blank balloon can highlight the spacebar. The level response contains an alphabet and round settings. The observed round supplied the live prompts through its visible UI.

1. Open the activity in a foreground Chrome window on Windows. Close DevTools. If the course's inactivity dialog is visible, use `Продолжить решение` to uncover the game. If the activity already shows the score and `ПОЕХАЛИ`, record the completed round. If the previous attempt ran out of lives, use `ПОВТОРИТЬ` to return to `Нажми … чтобы начать`.
2. From the skill folder, run `python -X utf8 scripts/balloon_solver.py`. It requires Python with Pillow and NumPy. It locates the on-screen keyboard, starts the round, waits out the countdown, then reads the highlighted key and sends input. It handles the spacebar and sends Cyrillic text for the variant that starts with `Ё`. The script keeps the game in its current Chrome window and stops at the end of one round, on Escape, or when Chrome loses focus or moves. Let it run through the entire round before issuing additional browser actions.
3. Use `--observe` to check keyboard detection without pressing any keys. Use `--arm-delay 5` if launching from a terminal window that requires time to return focus to Chrome. If the layout cannot be detected, bring the full keyboard into view and try observe mode again.
4. Verify `Round passed` against the live course. The successful dialog shows the typing speed and `ПОЕХАЛИ`. The completed level circle turns green. Continue with the visible `ПОЕХАЛИ` action when another activity is in scope. A failure dialog says `Закончились все жизни :(`.

## Windows input recovery

- If a lesson link is in the accessibility tree but clicking it reports unavailable input geometry, scroll the lesson row into the visible viewport and take a fresh observation before clicking.
- A wide diagram or drop zone can be clipped by the activity pane. Check whether the pane scrolls and take a fresh screenshot of the visible target before dropping. If you temporarily change browser zoom, restore the previous zoom when finished.
- If the tool reports user input since the last observation, obtain a fresh state before another action. In the observed Windows session, reselecting the current Chrome window from the inventory, activating it, and recapturing its state restored input. An explicit tool stop ends UI actions for that turn.
- If the Windows JavaScript session hangs and the Computer Use skill's recovery calls for a reset, reinitialize `@oai/sky`, select the current window again, and inspect the exercise before repeating any interrupted input.
- If the tool pauses for a presence check, tell the user as soon as the tool exposes the prompt. When control returns, inspect the current card and its credit state before repeating the last action. A submission can register even if the input call times out.
