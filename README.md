# Weekly Study Time Tracker

A menu-driven Python application for recording and analysing a student's study time over one week. This project was created as a beginner-level Python capstone.

## Features

- Add a study session (day, subject, and minutes).
- Save sessions permanently in `study_log.csv`.
- View saved sessions when the program runs again.
- Calculate total study time, average session length, and longest session using NumPy.
- Use Pandas to calculate total minutes by subject and by day.
- Generate a subject-wise bar chart and a day-wise line chart using Matplotlib.
- Validate input and handle common file/data errors.

## Project files

```text
Weekly_Study_Time_Tracker/
│
├── study_tracker.py
├── study_log.csv
├── requirements.txt
├── README.md
├── subject_study_chart.png
└── daily_study_chart.png
```

## Requirements

- Python 3.9 or later
- NumPy
- Pandas
- Matplotlib

## Setup and run

1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the program:

   ```bash
   python study_tracker.py
   ```

5. Choose an option from the menu. Select `5` to exit.

The CSV file is stored in the same folder as the Python file. Keep the terminal's current working directory set to this project folder when running the program.

## Sample data

The included `study_log.csv` contains 12 sample sessions across three subjects and five different days. Day numbering follows the assignment: 1 = Monday, 2 = Tuesday, ..., 7 = Sunday.

## Sample test results

| Test | Input/action | Expected result |
|---|---|---|
| Valid entry | Day `2`, subject `Python`, minutes `45` | Session is accepted and appended to the CSV file. |
| Invalid minutes | Enter `0`, a negative number, or non-numeric text for minutes | Program displays a clear error and does not save the invalid session. |
| Missing CSV | Temporarily rename `study_log.csv`, run the program, and choose summary or charts | Program displays a clear missing-file message instead of crashing. |

## Observations from the included sample charts

1. The subject-wise bar chart shows that Python received the most study time (205 minutes), followed by Web Development (170 minutes) and Mathematics (150 minutes). This means Python has the highest total in the sample week.
2. The day-wise line chart shows that Tuesday and Friday had the highest recorded study time (110 minutes each). Wednesday and Thursday had the lowest recorded time (100 minutes each) among the five days with sessions.

These observations are based on the included sample CSV (12 sessions, 525 minutes in total). If the CSV is changed, regenerate the charts and update the observations.

## Concepts used

- **Class and object:** `StudySession` represents one study session.
- **Constructor:** `__init__()` assigns the day, subject, and minutes.
- **Functions:** Separate functions handle adding, viewing, analysing, and plotting.
- **Loop and conditions:** A `while` loop keeps the menu running; `if/elif/else` handles the selected option.
- **CSV storage:** Pandas reads and writes the study records.
- **NumPy:** Performs numerical calculations on the minutes array.
- **Pandas:** Groups study minutes by subject and day.
- **Matplotlib:** Creates and saves the two charts.
- **Exception handling:** `try/except` displays understandable error messages.

## Notes

- The sample CSV is included so the program can be tested immediately.
- New sessions are appended to the CSV and remain available on the next run.
- The charts are regenerated from the current CSV data when option 4 is selected.
