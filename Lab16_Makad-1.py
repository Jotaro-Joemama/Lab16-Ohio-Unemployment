"""
Program: Lab 16 - Ohio Unemployment Data
Author: Makaden Eveland
Purpose: Read Ohio unemployment data from a CSV file, convert the dates and
         unemployment rates, and create a time-series line plot.
Starter Code: No starter code used. The OHUR.csv data file was provided
              with the assignment.
Date: 2026-12-06
"""

import matplotlib.pyplot as plt
import csv
from datetime import datetime
from pathlib import Path


def main():
    """Read the Ohio unemployment CSV file and save a line plot."""
    csv_file = Path(__file__).parent / "OHUR.csv"
    dates = []
    unemployment_rates = []

    try:
        with csv_file.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            header = next(reader)

            date_index = None
            rate_index = None

            # Use enumerate() to identify the needed columns in the header.
            for index, column_name in enumerate(header):
                if column_name.strip().upper() == "DATE":
                    date_index = index
                elif column_name.strip().upper() == "OHUR":
                    rate_index = index

            if date_index is None or rate_index is None:
                raise ValueError("The CSV file must contain DATE and OHUR columns.")

            for row in reader:
                try:
                    date = datetime.strptime(row[date_index], "%Y-%m-%d")
                    rate = float(row[rate_index])
                except (ValueError, IndexError) as error:
                    print(f"Skipping invalid row {row}: {error}")
                else:
                    dates.append(date)
                    unemployment_rates.append(rate)

    except FileNotFoundError:
        print("Error: OHUR.csv was not found. Put it in the same folder as this script.")
        return
    except (OSError, ValueError) as error:
        print(f"Error reading the CSV file: {error}")
        return

    if not dates:
        print("No valid unemployment data was found.")
        return

    plt.figure(figsize=(12, 6))
    plt.plot(dates, unemployment_rates, linewidth=1.5)
    plt.title("Ohio Unemployment (by Month): 1976 - 2022")
    plt.xlabel("Date")
    plt.ylabel("Unemp Rate")
    plt.grid(True)
    plt.tight_layout()

    output_file = Path(__file__).parent / "ohio_unemployment.png"
    plt.savefig(output_file)
    plt.close()


if __name__ == "__main__":
    main()
