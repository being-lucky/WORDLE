# Word Guess — Python Terminal Game

A Wordle-inspired terminal game built with Python. Choose a word length from 3 to 9 letters, receive a first-letter hint, and try to identify the hidden word.

## Features
- Seven selectable word lengths (3–9).
- Random word selection from a built-in word bank.
- Colour-coded feedback: green for a correct letter in the correct position, yellow for a correct letter in another position, and red for a letter not present.
- Input validation for word length and alphabetic guesses.
- One guess per letter in the selected word length.
- CSV game history recording date, player, secret word, result and attempts.
- Menu options to play, view history or quit.

## Technologies
- Python
- Standard-library modules: `random`, `time`, `csv`, `os`, `datetime`

## Run
```bash
python word_guess.py
```

The program creates `history.csv` in the working directory when a game is saved.

## Project files
- `word_guess.py` — source code.
- Academic project presentation is available in the portfolio download package.

## Scope
This is a local, terminal-based learning project. It does not include a graphical interface, online multiplayer, or cloud-synced game history.
