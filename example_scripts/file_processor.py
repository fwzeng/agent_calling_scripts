"""
File Processing Utility
Processes text files and performs various operations.
Supports counting lines, words, and characters.
Can handle multiple file formats including txt, csv, and log files.
"""

import sys
from pathlib import Path


def process_file(filepath):
    """Process a text file and display statistics."""
    path = Path(filepath)
    
    if not path.exists():
        print(f"[ERROR] File not found: {filepath}")
        return
    
    print(f"[INFO] Processing file: {path.name}")
    print(f"   Path: {path.absolute()}")
    print(f"   Size: {path.stat().st_size} bytes")
    
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            lines = content.split('\n')
            words = content.split()
            
            print(f"\n[STATS] Statistics:")
            print(f"   Lines: {len(lines)}")
            print(f"   Words: {len(words)}")
            print(f"   Characters: {len(content)}")
            
        print("\n[SUCCESS] File processed successfully!")
        
    except Exception as e:
        print(f"[ERROR] Error processing file: {e}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python file_processor.py <file_path>")
        print("\nExample: python file_processor.py data.txt")
        sys.exit(1)
    
    for filepath in sys.argv[1:]:
        process_file(filepath)
        print()

