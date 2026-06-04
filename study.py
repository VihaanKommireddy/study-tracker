"""
study.py — a simple command-line study-time tracker.

What it does: lets you log study sessions (subject + minutes), saves them to a
file so they survive after you quit, and shows you stats about your studying.

Run it from the terminal with:  python3 study.py
"""

# ---------------------------------------------------------------------------
# 1. IMPORTS + WHERE THE DATA LIVES
# ---------------------------------------------------------------------------
# These three modules all come built into Python — nothing to install.
import json       # turns Python data into text we can save, and back again
import os         # helps us build a file path that works from any folder
from datetime import datetime  # gives us the current date and time

# We want sessions.json to sit RIGHT NEXT TO this script, not wherever you
# happen to be when you run the command. So we ask Python for this file's own
# folder (__file__ is the path to study.py) and join "sessions.json" onto it.
SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))
SESSIONS_FILE = os.path.join(SCRIPT_FOLDER, "sessions.json")


# ---------------------------------------------------------------------------
# 2. LOAD SAVED SESSIONS (read the file safely)
# ---------------------------------------------------------------------------
def load_sessions():
    """Return the list of saved sessions, or an empty list if there are none.

    We guard this carefully because the file might not exist yet (first run),
    or could be empty/damaged. In any of those cases we just return [] instead
    of crashing — a program that crashes on startup is no fun for anyone.
    """
    # If the file isn't there yet, there's simply nothing to load.
    if not os.path.exists(SESSIONS_FILE):
        return []

    try:
        # "r" means open for reading. The "with" block auto-closes the file.
        with open(SESSIONS_FILE, "r") as f:
            return json.load(f)  # parse the JSON text into a Python list
    except (json.JSONDecodeError, ValueError):
        # The file existed but wasn't valid JSON (e.g. it was empty or edited
        # by hand into something broken). Don't crash — start fresh.
        return []


# ---------------------------------------------------------------------------
# 3. SAVE SESSIONS (write the file)
# ---------------------------------------------------------------------------
def save_sessions(sessions):
    """Write the full list of sessions back to disk.

    This is the line that makes your data 'stick' — without it, everything you
    logged would vanish the moment the program closes.
    """
    # "w" means open for writing (it replaces the old file contents).
    with open(SESSIONS_FILE, "w") as f:
        # indent=2 just makes the saved file nicely readable if you open it.
        json.dump(sessions, f, indent=2)


# ---------------------------------------------------------------------------
# 4. LOG A STUDY SESSION (menu option 1)
# ---------------------------------------------------------------------------
def log_session():
    """Ask the user for a subject and minutes, then save one new session."""

    # --- Ask for the subject ---
    # We loop until they type something real. .strip() removes spaces at the
    # ends, and .title() makes "math", "Math", and "MATH" all become "Math"
    # so they get counted together in the stats instead of as 3 subjects.
    while True:
        subject = input("Subject: ").strip().title()
        if subject:          # an empty string is "falsy", so this skips blanks
            break
        print("Please type a subject name.")

    # --- Ask for the minutes ---
    # input() always gives back text, so "45" is the string "45", not a number.
    # We try to turn it into an int and check it's positive. If that fails, we
    # explain and ask again. (Rule of thumb: never trust raw user input.)
    while True:
        minutes_text = input("Minutes studied: ").strip()
        try:
            minutes = int(minutes_text)   # may raise ValueError if it's "abc"
            if minutes > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("That's not a whole number — try something like 45.")

    # --- Build one session and save it ---
    # A dictionary is a labeled bundle of values. This is one study session.
    new_session = {
        "subject": subject,
        "minutes": minutes,
        # isoformat gives a clean text timestamp like "2026-06-04T10:12:33".
        # timespec="seconds" just trims off the messy microseconds.
        "timestamp": datetime.now().isoformat(timespec="seconds"),
    }

    sessions = load_sessions()    # get what's already saved
    sessions.append(new_session)  # add the new one to the end of the list
    save_sessions(sessions)       # write the whole list back to the file

    print(f"Saved! {minutes} minutes of {subject}.\n")


# ---------------------------------------------------------------------------
# 5. VIEW STATS (menu option 2)
# ---------------------------------------------------------------------------
def view_stats():
    """Show total study time and a per-subject breakdown."""
    sessions = load_sessions()

    # Nothing logged yet? Say so and head back to the menu.
    if not sessions:
        print("No sessions logged yet. Log one first!\n")
        return

    # --- Totals ---
    # sum() with a "generator" adds up the "minutes" value of every session.
    total_minutes = sum(s["minutes"] for s in sessions)
    total_hours = total_minutes / 60   # 90 minutes -> 1.5 hours

    # --- Per-subject breakdown ---
    # We build a dictionary that maps each subject to its running total.
    # For each session, .get(subject, 0) reads the current total (or 0 if this
    # subject is new) and we add this session's minutes onto it.
    per_subject = {}
    for s in sessions:
        subject = s["subject"]
        per_subject[subject] = per_subject.get(subject, 0) + s["minutes"]

    # --- Print it all ---
    print("\n----- Your Study Stats -----")
    print(f"Sessions logged: {len(sessions)}")
    print(f"Total time: {total_minutes} minutes ({total_hours:.1f} hours)")
    print("By subject:")

    # sorted(...) orders the subjects by minutes, biggest first (reverse=True),
    # so your most-studied subject shows up at the top of the list.
    for subject, minutes in sorted(per_subject.items(),
                                   key=lambda pair: pair[1],
                                   reverse=True):
        print(f"  - {subject}: {minutes} minutes")
    print()  # a blank line so it doesn't crowd the menu


# ---------------------------------------------------------------------------
# 6. THE MENU LOOP (ties everything together)
# ---------------------------------------------------------------------------
def main():
    """Show the menu over and over until the user chooses to quit."""
    print("Welcome to your Study Tracker!")

    # "while True" loops forever — the only way out is the 'break' below,
    # which runs when the user picks option 3. That's what keeps bringing
    # you back to the menu after each action.
    while True:
        print("What would you like to do?")
        print("  (1) Log a study session")
        print("  (2) View my stats")
        print("  (3) Quit")

        choice = input("Pick 1, 2, or 3: ").strip()

        if choice == "1":
            log_session()
        elif choice == "2":
            view_stats()
        elif choice == "3":
            print("Bye! Keep studying.")
            break
        else:
            print("Please pick 1, 2, or 3.\n")


# ---------------------------------------------------------------------------
# 7. PROGRAM ENTRY POINT
# ---------------------------------------------------------------------------
# This line means: "only run main() if this file was run directly (python3
# study.py), not if it was imported by another file." It's a standard Python
# pattern you'll see in almost every program.
if __name__ == "__main__":
    main()
