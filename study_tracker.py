"""
Weekly Study Time Tracker
A beginner-friendly, menu-driven Python capstone project.

Run:
    pip install -r requirements.txt
    python study_tracker.py
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "study_log.csv"
SUBJECTS = ["Python", "Mathematics", "Web Development"]


class StudySession:
    """Stores the details of one study session."""

    def __init__(self, day, subject, minutes):
        self.day = int(day)
        self.subject = subject.strip()
        self.minutes = int(minutes)

    def to_dict(self):
        """Convert one session into a dictionary for CSV storage."""
        return {
            "day": self.day,
            "subject": self.subject,
            "minutes": self.minutes
        }


def create_csv_if_missing():
    """Create the CSV file with headings if it does not exist."""
    if not os.path.exists(CSV_FILE):
        empty_data = pd.DataFrame(columns=["day", "subject", "minutes"])
        empty_data.to_csv(CSV_FILE, index=False)


def load_sessions():
    """Read saved sessions from the CSV file."""
    if not os.path.exists(CSV_FILE):
        print("\nNo CSV file found yet. A new file will be created when you add a session.")
        return []

    try:
        data = pd.read_csv(CSV_FILE)
        sessions = []

        for _, row in data.iterrows():
            sessions.append(
                StudySession(row["day"], row["subject"], row["minutes"])
            )
        return sessions

    except pd.errors.EmptyDataError:
        print("\nThe CSV file is empty. No saved sessions to display.")
        return []
    except (KeyError, ValueError) as error:
        print(f"\nCould not read the CSV data: {error}")
        return []


def add_session(sessions):
    """Ask the user for session details and save a valid session."""
    print("\n--- Add a Study Session ---")

    try:
        day = int(input("Enter day (1=Monday, 2=Tuesday, ..., 7=Sunday): "))
        if day < 1 or day > 7:
            print("Invalid day. Please enter a number from 1 to 7.")
            return

        subject = input("Enter subject: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))
        if minutes <= 0:
            print("Invalid minutes. Please enter a positive whole number.")
            return

        session = StudySession(day, subject, minutes)
        sessions.append(session)

        # Save the new session immediately so it is not lost after exit.
        create_csv_if_missing()
        new_row = pd.DataFrame([session.to_dict()])
        new_row.to_csv(CSV_FILE, mode="a", header=False, index=False)

        print("Study session added and saved successfully!")

    except ValueError:
        print("Invalid input. Day and minutes must be whole numbers.")
    except OSError as error:
        print(f"File error while saving the session: {error}")


def view_sessions(sessions):
    """Display all sessions currently saved in memory."""
    print("\n--- Saved Study Sessions ---")

    if not sessions:
        print("No study sessions found.")
        return

    print(f"{'Day':<8}{'Subject':<22}{'Minutes':>10}")
    print("-" * 40)

    day_names = {
        1: "Monday", 2: "Tuesday", 3: "Wednesday",
        4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"
    }

    for session in sessions:
        print(f"{day_names[session.day]:<8}{session.subject:<22}{session.minutes:>10}")


def show_summary():
    """Use NumPy and Pandas to calculate and display study statistics."""
    print("\n--- Study Time Summary ---")

    try:
        data = pd.read_csv(CSV_FILE)

        if data.empty:
            print("There are no sessions to analyse yet.")
            return

        # NumPy array created from the minutes column.
        minutes_array = np.array(data["minutes"], dtype=int)

        total_minutes = np.sum(minutes_array)
        average_minutes = np.mean(minutes_array)
        longest_session = np.max(minutes_array)

        print(f"Total study time: {total_minutes} minutes ({total_minutes / 60:.2f} hours)")
        print(f"Average session length: {average_minutes:.2f} minutes")
        print(f"Longest study session: {longest_session} minutes")

        print("\nTotal minutes by subject:")
        subject_summary = data.groupby("subject")["minutes"].sum()
        print(subject_summary.to_string())

        print("\nTotal minutes by day (1=Monday, 7=Sunday):")
        day_summary = data.groupby("day")["minutes"].sum().sort_index()
        print(day_summary.to_string())

    except FileNotFoundError:
        print("Error: study_log.csv was not found. Add a session or restore the CSV file.")
    except (KeyError, ValueError) as error:
        print(f"Could not calculate the summary because the CSV data is invalid: {error}")
    except pd.errors.EmptyDataError:
        print("Error: study_log.csv is empty or has no column headings.")


def display_charts():
    """Create a subject bar chart and a day-wise line chart using Matplotlib."""
    print("\n--- Creating Study Charts ---")

    try:
        data = pd.read_csv(CSV_FILE)

        if data.empty:
            print("No data available. Add study sessions before creating charts.")
            return

        # Total minutes for each subject.
        subject_totals = data.groupby("subject")["minutes"].sum()

        plt.figure(figsize=(8, 5))
        subject_totals.plot(kind="bar")
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig("subject_study_chart.png")
        plt.show()
        plt.close()

        # Total minutes for each day, displayed in Monday-to-Sunday order.
        day_names = ["Monday", "Tuesday", "Wednesday", "Thursday",
                     "Friday", "Saturday", "Sunday"]
        daily_totals = data.groupby("day")["minutes"].sum().reindex(
            range(1, 8), fill_value=0
        )

        plt.figure(figsize=(9, 5))
        plt.plot(day_names, daily_totals.values, marker="o")
        plt.title("Total Study Minutes by Day")
        plt.xlabel("Day of the Week")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=25)
        plt.tight_layout()
        plt.savefig("daily_study_chart.png")
        plt.show()
        plt.close()

        print("Both charts were displayed and saved as PNG files.")

    except FileNotFoundError:
        print("Error: study_log.csv was not found. Add a session or restore the CSV file.")
    except (KeyError, ValueError) as error:
        print(f"Could not create charts because the CSV data is invalid: {error}")
    except pd.errors.EmptyDataError:
        print("Error: study_log.csv is empty or has no column headings.")


def display_menu():
    """Display the main menu."""
    print("\n========== WEEKLY STUDY TIME TRACKER ==========")
    print("1. Add a study session")
    print("2. View saved sessions")
    print("3. Show study summary")
    print("4. Display charts")
    print("5. Exit")


def main():
    """Run the application until the user chooses Exit."""
    sessions = load_sessions()
    print(f"\nLoaded {len(sessions)} saved session(s).")

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_session(sessions)
        elif choice == "2":
            view_sessions(sessions)
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using the Weekly Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
