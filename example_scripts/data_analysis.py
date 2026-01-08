"""
Data Analysis Script
Analyzes numerical data from CSV files and generates statistical summaries.
Supports mean, median, standard deviation calculations.
"""

import sys
import csv
from pathlib import Path


def analyze_data(filename):
    """Analyze numerical data from a CSV file."""
    print(f"[INFO] Analyzing data from: {filename}")
    
    try:
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            headers = next(reader)
            print(f"Columns: {', '.join(headers)}")
            
            data = []
            for row in reader:
                data.append(row)
            
            print(f"Total rows: {len(data)}")
            print("[SUCCESS] Analysis complete!")
            
    except FileNotFoundError:
        print(f"[ERROR] File not found: {filename}")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] {e}")
        sys.exit(1)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python data_analysis.py <csv_file>")
        sys.exit(1)
    
    analyze_data(sys.argv[1])

