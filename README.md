# algoritmika-solver-skill

Agent skill for working through [Algoritmika courses](https://learn.algoritmika.su/course) in a browser. It checks lesson progress, explains solutions, and completes and submits exercises on request.

## Quick Start

```sh
git clone https://github.com/tonvarex/algoritmika-solver-skill.git
```

Copy the entire [`skill`](skill/) folder into your agent's skills directory and name it `algoritmika-solver-skill`. Open Algoritmika, sign in, and ask your agent something like:

- “Check my progress in Module 2.”
- “Explain how to solve the current exercise.”
- “Complete and submit the exercises in this lesson.”

## Быстрый старт

1. Склонируйте репозиторий командой из раздела [Quick Start](#quick-start).
2. Скопируйте папку [`skill`](skill/) целиком в каталог скиллов вашего агента и переименуйте её в `algoritmika-solver-skill`.
3. Откройте [Алгоритмику](https://learn.algoritmika.su/course) и войдите в аккаунт. Попросите агента проверить прогресс, объяснить решение или выполнить задания нужного урока.

## Features

- Finds unfinished exercises and checks the results recorded by Algoritmika.
- Covers question cards, Python exercises, and projects that require teacher review.
- Includes an optional Windows helper for the timed balloon exercise. It requires Python, NumPy, and Pillow.

## Compatibility

Tested only in Codex. Other agents should be able to use the skill if they can load `SKILL.md` and interact with the course in a browser, including reading the page and using its controls.

## License

[MIT](LICENSE)
