# Study Tracker

A simple command-line tool to log how much time you spend studying and see where it goes. Built in pure Python — no libraries to install.

> My first real Python program: log study sessions, save them so they stick, and view stats on your time.

## What it does

- **Log a session** — enter a subject and how many minutes you studied
- **View stats** — see total time (minutes + hours) and a breakdown of minutes per subject
- **Saves your data** — every session is stored in `sessions.json`, so your history is still there after you quit and reopen

Each session also records a timestamp (the date and time you logged it), which leaves room for future features like "time studied this week."

## Requirements

- Python 3 (built and tested on Python 3.13)
- That's it — only Python's built-in modules (`json`, `os`, `datetime`) are used

## How to run it

From the terminal:

```bash
python3 study.py
```

You'll see a menu:

```
What would you like to do?
  (1) Log a study session
  (2) View my stats
  (3) Quit
```

Pick `1` to log, `2` to view, `3` to quit. It returns to the menu after each action until you choose Quit.

## Example

```
Pick 1, 2, or 3: 2

----- Your Study Stats -----
Sessions logged: 3
Total time: 90 minutes (1.5 hours)
By subject:
  - Math: 60 minutes
  - Reading: 30 minutes
```

## How your data is stored

Sessions are saved as a list in `sessions.json`, next to the program. One entry looks like this:

```json
{
  "subject": "Math",
  "minutes": 45,
  "timestamp": "2026-06-04T10:12:33"
}
```

Subjects are tidied up automatically — `math`, `Math`, and `MATH` all count as the same subject so your stats don't get split.

## Ideas for later

- "Time studied this week" using the saved timestamps
- A study streak counter
- Export stats to a text or CSV file

---

Built by [Vihaan Kommireddy](https://github.com/VihaanKommireddy).
