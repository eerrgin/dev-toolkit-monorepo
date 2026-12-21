"""Read a CSV string and report the number of records."""
from commands.csv_tools import read_rows

SAMPLE = "name,score\nAda,95\nGrace,98\n"

if __name__ == "__main__":
    rows = read_rows(SAMPLE)
    print(f"Loaded {len(rows)} records")
    for row in rows:
        print(row["name"], row["score"])
