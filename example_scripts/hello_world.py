"""
Simple Hello World Script
Demonstrates basic Python script execution.
Prints a friendly greeting message.
"""

import sys
from datetime import datetime


def main():
    """Print a friendly greeting."""
    print("=" * 50)
    print("*** Hello from the Script Agent! ***")
    print("=" * 50)
    print(f"\nCurrent time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Python version: {sys.version.split()[0]}")
    
    if len(sys.argv) > 1:
        print(f"\nArguments received: {', '.join(sys.argv[1:])}")
    else:
        print("\nNo arguments provided.")
    
    print("\n[SUCCESS] Script executed successfully!")


if __name__ == '__main__':
    main()

