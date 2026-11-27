# algoritmika-solver-skill

Agent skill for working through [Algoritmika courses](https://learn.algoritmika.su/course) in a browser. It checks lesson progress, explains solutions, and completes and submits exercises on request.

## Quick Start

1. Run this command in a terminal with Node.js 22.20 or later. Select your agent if prompted.

   ```sh
   npx skills add tonvarex/algoritmika-solver-skill -g
   ```

2. Open [Algoritmika](https://learn.algoritmika.su/course) and sign in.
3. Try one of these prompts in your agent.

   - “Check my progress in Module 2.”
   - “Explain how to solve the current exercise.”
   - “Complete and submit the exercises in this lesson.”

## Быстрый старт

1. Выполните команду в терминале с Node.js 22.20 или новее. Если установщик спросит, выберите своего агента.

   ```sh
   npx skills add tonvarex/algoritmika-solver-skill -g
   ```

2. Откройте [Алгоритмику](https://learn.algoritmika.su/course) и войдите в аккаунт.
3. Попросите агента проверить прогресс по модулю, объяснить текущее задание или выполнить и отправить задания выбранного урока.

## Features

- Finds unfinished exercises and checks the results recorded by Algoritmika.
- Covers question cards, Python exercises, and projects that require teacher review.
- Includes an optional Windows helper for the timed balloon exercise. It requires Python, NumPy, and Pillow.

## Compatibility

Tested only in Codex. Other agents should be able to use the skill if they can load `SKILL.md` and interact with the course in a browser, including reading the page and using its controls.

## License

[MIT](LICENSE)
