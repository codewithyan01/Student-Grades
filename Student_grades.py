"""
============================================================
  STUDENT GRADE TRACKER
  Built by: Sayan Nandi
  Language: Python
  What it does: Add students, record their grades, save
                them to a file, and see stats like average,
                highest, lowest grade and GPA.
============================================================
"""

import json  # used to save/load data from a file
import os  # used to check if the file exists


# ──────────────────────────────────────────────
#  CONSTANTS  (things that never change)
# ──────────────────────────────────────────────

DATA_FILE = "grades.json"  # the file where all data is saved


# ──────────────────────────────────────────────
#  FILE FUNCTIONS  (saving and loading data)
# ──────────────────────────────────────────────


def load_data():
    """
    Reads student data from the JSON file.
    If the file doesn't exist yet, it returns an empty dictionary.

    A dictionary looks like this:
    {
        "Sayan": [85, 90, 78],
        "Riya":  [92, 88, 95]
    }
    """
    if os.path.exists(DATA_FILE):  # check if file already exists
        with open(DATA_FILE, "r") as f:  # open the file in read mode
            return json.load(f)  # convert JSON text → Python dict
    return {}  # file doesn't exist → start fresh


def save_data(data):
    """
    Saves the student dictionary back into the JSON file.
    indent=4 makes the file human-readable (nicely formatted).
    """
    with open(DATA_FILE, "w") as f:  # open file in write mode
        json.dump(data, f, indent=4)  # convert Python dict → JSON text


# ──────────────────────────────────────────────
#  GRADE FUNCTIONS  (the maths)
# ──────────────────────────────────────────────


def calculate_gpa(average):
    """
    Converts a percentage average into a GPA on a 10-point scale.
    Uses simple range checks with if/elif.

    Example:  average = 88  →  GPA = 8.0
    """
    if average >= 90:
        return 10.0
    elif average >= 80:
        return 8.0 + (average - 80) / 10  # scales between 8.0 and 9.9
    elif average >= 70:
        return 7.0 + (average - 70) / 10
    elif average >= 60:
        return 6.0 + (average - 60) / 10
    elif average >= 50:
        return 5.0 + (average - 50) / 10
    else:
        return round(average / 10, 1)  # below 50 → simple division


def get_grade_letter(average):
    """
    Returns a letter grade (A+, A, B, etc.) based on the average.
    """
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def compute_stats(grades):
    """
    Takes a list of grades and returns a dictionary of stats.

    Example input:  [85, 90, 78]
    Example output: { "average": 84.33, "highest": 90, "lowest": 78,
                      "gpa": 8.43, "letter": "A" }
    """
    avg = sum(grades) / len(grades)  # sum all grades ÷ count
    stats = {
        "average": round(avg, 2),
        "highest": max(grades),  # built-in max() finds the largest
        "lowest": min(grades),  # built-in min() finds the smallest
        "gpa": round(calculate_gpa(avg), 2),
        "letter": get_grade_letter(avg),
    }
    return stats


# ──────────────────────────────────────────────
#  DISPLAY FUNCTIONS  (printing nicely)
# ──────────────────────────────────────────────


def print_separator():
    """Prints a line of dashes — just to make output look neat."""
    print("-" * 50)


def display_student(name, grades):
    """
    Prints a formatted report card for one student.
    """
    if not grades:  # empty list → no grades yet
        print(f"  {name}: No grades recorded yet.")
        return

    stats = compute_stats(grades)

    print_separator()
    print(f"  Student  : {name}")
    print(f"  Grades   : {grades}")
    print(f"  Average  : {stats['average']}%")
    print(f"  Highest  : {stats['highest']}%")
    print(f"  Lowest   : {stats['lowest']}%")
    print(f"  GPA      : {stats['gpa']} / 10")
    print(f"  Grade    : {stats['letter']}")
    print_separator()


def display_all(data):
    """
    Loops through every student and prints their report card.
    """
    if not data:  # empty dict → no students added
        print("\n  No students in the system yet.")
        return

    print("\n  ========== ALL STUDENTS ==========")
    for name, grades in data.items():  # .items() gives (key, value) pairs
        display_student(name, grades)


# ──────────────────────────────────────────────
#  ACTION FUNCTIONS  (what each menu option does)
# ──────────────────────────────────────────────


def add_student(data):
    """
    Asks for a student name and adds them to the dictionary
    (with an empty grades list to start).
    """
    name = input("\n  Enter student name: ").strip().title()
    # .strip()  → removes accidental spaces at start/end
    # .title()  → makes "sayan nandi" → "Sayan Nandi"

    if name in data:
        print(f"  '{name}' already exists!")
    else:
        data[name] = []  # empty list for their grades
        save_data(data)
        print(f"  Student '{name}' added successfully!")


def add_grade(data):
    if not data:
        print("\n  No students yet. Add a student first.")
        return

    name = input("\n  Enter student name: ").strip().title()

    if name not in data:
        print(f"  Student '{name}' not found.")
        return

    raw = input(f"  Enter grades for {name} separated by commas (e.g. 85, 90, 78): ")

    # split("," ) breaks the string into a list wherever there's a comma
    # "85, 90, 78".split(",")  →  ["85", " 90", " 78"]
    parts = raw.split(",")

    valid = []
    invalid = []

    for part in parts:
        try:
            grade = float(part.strip())  # .strip() removes spaces around each number
            if 0 <= grade <= 100:
                valid.append(grade)
            else:
                invalid.append(part.strip())
        except ValueError:
            invalid.append(part.strip())  # couldn't convert to number

    if valid:
        data[name].extend(valid)  # extend() adds a whole list at once
        save_data(data)  # append() adds only one item — extend() adds many
        print(f"  Added {len(valid)} grade(s) for {name}: {valid}")

    if invalid:
        print(f"  Skipped invalid entries: {invalid}")


def view_student(data):
    """
    Asks for a student name and prints their individual report card.
    """
    if not data:
        print("\n  No students yet.")
        return

    name = input("\n  Enter student name: ").strip().title()

    if name not in data:
        print(f"  Student '{name}' not found.")
    else:
        display_student(name, data[name])


def delete_student(data):
    """
    Removes a student and all their grades from the system.
    Asks for confirmation before deleting.
    """
    if not data:
        print("\n  No students to delete.")
        return

    name = input("\n  Enter student name to delete: ").strip().title()

    if name not in data:
        print(f"  Student '{name}' not found.")
        return

    confirm = (
        input(f"  Are you sure you want to delete '{name}'? (yes/no): ").strip().lower()
    )
    if confirm == "yes":
        del data[name]  # remove the key from dictionary
        save_data(data)
        print(f"  '{name}' deleted successfully.")
    else:
        print("  Deletion cancelled.")


def show_class_summary(data):
    """
    Shows a quick summary table of all students side-by-side,
    sorted from highest average to lowest.
    """
    if not data:
        print("\n  No students yet.")
        return

    print("\n  ========== CLASS SUMMARY ==========")
    print(f"  {'Name':<20} {'Avg':>6}  {'GPA':>5}  {'Grade':>5}")
    print("  " + "-" * 40)

    # Build a list of (name, stats) and sort by average descending
    rows = []
    for name, grades in data.items():
        if grades:
            s = compute_stats(grades)
            rows.append((name, s))

    rows.sort(key=lambda x: x[1]["average"], reverse=True)
    # lambda is a tiny one-line function: x[1]["average"] picks the average
    # reverse=True → highest first

    for name, s in rows:
        print(f"  {name:<20} {s['average']:>5}%  {s['gpa']:>5}  {s['letter']:>5}")

    print("  " + "-" * 40)


# ──────────────────────────────────────────────
#  MAIN MENU  (the loop that keeps the app running)
# ──────────────────────────────────────────────


def main():
    """
    The main function — runs an infinite loop showing the menu,
    reads the user's choice, and calls the right function.
    The loop only exits when the user picks option 7.
    """
    data = load_data()  # load saved data from file on startup

    print("   ╔══════════════════════════════════╗")
    print("   ║    STUDENT GRADE TRACKER v1.0    ║")
    print("   ╚══════════════════════════════════╝")

    while True:  # keep showing the menu until user exits

        print("\n  ─── MENU ───────────────────────")
        print("  1. Add a student")
        print("  2. Add a grade")
        print("  3. View a student's report")
        print("  4. View all students")
        print("  5. Class summary (ranked)")
        print("  6. Delete a student")
        print("  7. Exit")
        print("  ────────────────────────────────")

        choice = input("  Choose an option (1–7): ").strip()

        # Match user's choice to the right function
        if choice == "1":
            add_student(data)
        elif choice == "2":
            add_grade(data)
        elif choice == "3":
            view_student(data)
        elif choice == "4":
            display_all(data)
        elif choice == "5":
            show_class_summary(data)
        elif choice == "6":
            delete_student(data)
        elif choice == "7":
            print("\n  Goodbye! Data has been saved.\n")
            break  # break exits the while loop → program ends
        else:
            print("  Invalid choice — please enter a number from 1 to 7.")


# ──────────────────────────────────────────────
#  ENTRY POINT
# ──────────────────────────────────────────────

# This is standard Python. When you run   python grade_tracker.py
# Python sets __name__ to "__main__", so main() gets called.
# If someone imports this file into another script, main() won't auto-run.

if __name__ == "__main__":
    main()
