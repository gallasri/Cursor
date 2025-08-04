#!/usr/bin/env python3
"""
A program that reads a text file and outputs the number of lines in that file.
"""

import sys
import os

def count_lines(filename):
    """
    Count the number of lines in a text file.
    
    Args:
        filename (str): Path to the text file
        
    Returns:
        int: Number of lines in the file
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            return len(lines)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return -1
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'.")
        return -1
    except Exception as e:
        print(f"Error reading file '{filename}': {e}")
        return -1

def main():
    """Main function to handle command line arguments and execute line counting."""
    if len(sys.argv) != 2:
        print("Usage: python line_counter.py <filename>")
        print("Example: python line_counter.py sample.txt")
        sys.exit(1)
    
    filename = sys.argv[1]
    
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' does not exist.")
        sys.exit(1)
    
    line_count = count_lines(filename)
    
    if line_count >= 0:
        print(f"The file '{filename}' contains {line_count} lines.")
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()