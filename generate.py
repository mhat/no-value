#!/usr/bin/env python3
"""
Generate backdated git commits that spell "NO VALUE" on the GitHub contributions heatmap.
Each year from 2008–2026 gets the message centered in its contribution grid.

Uses git fast-import for speed (~seconds instead of hours).

Usage:
    cd colorful-heatmap/
    python3 generate.py
"""

import os
import subprocess
from datetime import date, timedelta

# 5×7 pixel font (each char is 5 cols × 7 rows)
# Rows are top-to-bottom, cols are left-to-right
# 1 = lit pixel, 0 = dark
FONT = {
    "N": [
        [1, 0, 0, 0, 1],
        [1, 1, 0, 0, 1],
        [1, 0, 1, 0, 1],
        [1, 0, 0, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
    ],
    "O": [
        [0, 1, 1, 1, 0],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [0, 1, 1, 1, 0],
    ],
    "V": [
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [0, 1, 0, 1, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 1, 0, 0],
    ],
    "A": [
        [0, 1, 1, 1, 0],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
    ],
    "L": [
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 1, 1, 1, 1],
    ],
    "U": [
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [0, 1, 1, 1, 0],
    ],
    "E": [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 1, 1, 1, 0],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 1, 1, 1, 1],
    ],
    " ": [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0],
    ],
}

COMMITS_PER_DAY = 20
AUTHOR_NAME = "Matt Windbrook"
MESSAGE = "NO VALUE"


def text_to_grid(text):
    """Convert text to a pixel grid (7 rows × N cols) with 1-col gaps between chars
    and 3-col gaps for spaces."""
    rows = [[] for _ in range(7)]
    for i, ch in enumerate(text):
        if i > 0 and ch != " " and text[i - 1] != " ":
            # 1-col gap between letters
            for r in range(7):
                rows[r].append(0)
        glyph = FONT[ch]
        for r in range(7):
            rows[r].extend(glyph[r])
    return rows


def grid_width(grid):
    return len(grid[0]) if grid else 0


def year_info(year):
    """Return (grid_start, total_columns) for a year's heatmap grid.
    GitHub's grid starts on the Sunday of the week containing Jan 1."""
    jan1 = date(year, 1, 1)
    jan1_weekday = jan1.isoweekday() % 7  # Sunday=0, Monday=1, ..., Saturday=6
    grid_start = jan1 - timedelta(days=jan1_weekday)

    dec31 = date(year, 12, 31)
    dec31_weekday = dec31.isoweekday() % 7
    grid_end = dec31 + timedelta(days=(6 - dec31_weekday))

    total_days = (grid_end - grid_start).days + 1
    total_cols = total_days // 7

    return grid_start, total_cols


def generate_dates_for_year(year, grid):
    """Map lit pixels in the grid to actual dates for the given year."""
    grid_start, total_cols = year_info(year)
    w = grid_width(grid)

    offset = (total_cols - w) // 2
    if offset < 0:
        offset = 0

    dates = []
    for col in range(w):
        for row in range(7):
            if grid[row][col]:
                actual_col = offset + col
                day_offset = actual_col * 7 + row
                d = grid_start + timedelta(days=day_offset)
                if d.year == year:
                    dates.append(d)
    return dates


def main():
    # Read email from git config (not hardcoded to avoid scraping)
    result = subprocess.run(
        ["git", "config", "user.email"], capture_output=True, text=True
    )
    author_email = result.stdout.strip()
    if not author_email:
        print("Error: set git config user.email first")
        return

    # Init repo
    if not os.path.exists(".git"):
        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "config", "user.email", author_email], check=True)
        subprocess.run(["git", "config", "user.name", AUTHOR_NAME], check=True)

    grid = text_to_grid(MESSAGE)
    w = grid_width(grid)
    print(f'Text "{MESSAGE}" = {w} columns wide')

    for row in grid:
        print("".join("█" if p else " " for p in row))

    all_dates = []
    for year in range(2008, 2027):
        dates = generate_dates_for_year(year, grid)
        all_dates.extend(dates)
        print(f"  {year}: {len(dates)} lit pixels, {len(dates) * COMMITS_PER_DAY} commits")

    all_dates.sort()
    total_commits = len(all_dates) * COMMITS_PER_DAY
    print(f"\nTotal: {len(all_dates)} lit pixels, {total_commits} commits")
    print("Generating fast-import stream...")

    # Build the fast-import stream
    stream = []
    mark = 0
    file_content = ""

    for d in all_dates:
        timestamp = int(d.strftime("%s")) if hasattr(d, "strftime") else 0
        # Use noon UTC for the timestamp
        from calendar import timegm
        import time
        timestamp = timegm(d.timetuple()) + 12 * 3600  # noon UTC

        for j in range(COMMITS_PER_DAY):
            mark += 1
            file_content += f"{d} commit {j}\n"
            blob_data = file_content.encode("utf-8")

            stream.append(f"blob")
            stream.append(f"mark :{mark}")
            stream.append(f"data {len(blob_data)}")
            stream.append(file_content)  # fast-import reads exact byte count

            commit_mark = mark + 1
            mark += 1
            stream.append(f"commit refs/heads/main")
            stream.append(f"mark :{commit_mark}")
            stream.append(f"author {AUTHOR_NAME} <{author_email}> {timestamp} +0000")
            stream.append(f"committer {AUTHOR_NAME} <{author_email}> {timestamp} +0000")
            msg = f"NO VALUE ({d} #{j})"
            stream.append(f"data {len(msg)}")
            stream.append(msg)
            if commit_mark > 2:
                stream.append(f"from :{commit_mark - 2}")
            stream.append(f"M 100644 :{commit_mark - 1} contributions.txt")
            stream.append("")

    stream_str = "\n".join(stream)
    print(f"Stream size: {len(stream_str) // 1024} KB, {mark // 2} commits")
    print("Running git fast-import...")

    result = subprocess.run(
        ["git", "fast-import", "--quiet"],
        input=stream_str.encode("utf-8"),
        check=True,
        capture_output=True,
    )

    # Checkout the result
    subprocess.run(["git", "checkout", "main"], check=True, capture_output=True)

    print(f"\nDone! Created {total_commits} commits.")

    # Verify
    result = subprocess.run(
        ["git", "log", "--oneline"],
        capture_output=True, text=True
    )
    actual = len(result.stdout.strip().split("\n"))
    print(f"Verified: git log shows {actual} commits")
    print("Next: add a GitHub remote and push.")


if __name__ == "__main__":
    main()
