import os
import sys

# Function to check if a specific line exists in a given file
def check_line_in_file(line, file_path):
    """Check if a line exists in a file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        for file_line in f:
            # Check if the stripped line is a substring of any line in the file
            if line.strip() in file_line:
                return True
    return False

# Function to process the input file and compare its lines to the target
# This function handles both file and directory targets
def check_lines_in_target(input_file, target):
    """Check each line in the input file against the target file or directory."""

    # Case 1: Target is a single file
    if os.path.isfile(target):
        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:
                # Skip blank lines to improve performance
                if not line.strip():
                    continue

                # Check if the line exists in the target file
                if check_line_in_file(line, target):
                    print(f"100%: {line.strip()}")
                else:
                    print(f"  0%: {line.strip()}")

    # Case 2: Target is a directory
    elif os.path.isdir(target):
        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:
                # Skip blank lines to improve performance
                if not line.strip():
                    continue

                found = False  # Flag to track if the line is found

                # Walk through all files in the directory
                for root, _, files in os.walk(target):
                    for file_name in files:
                        file_path = os.path.join(root, file_name)

                        # Check if the line exists in the current file
                        if check_line_in_file(line, file_path):
                            found = True
                            break

                    if found:  # Exit early if the line is found
                        break

                # Output the result for the current line
                if found:
                    print(f"100%: {line.strip()}")
                else:
                    print(f"  0%: {line.strip()}")

    # Case 3: Target is neither a file nor a directory
    else:
        print(f"Error: Target {target} is neither a file nor a directory.")
        sys.exit(1)

# Entry point of the script
if __name__ == "__main__":
    # Ensure the correct number of arguments are provided
    if len(sys.argv) != 3:
        print("Usage: python check_lines.py <input_file> <target_file_or_directory>")
        sys.exit(1)

    input_file = sys.argv[1]  # Path to the input file
    target = sys.argv[2]      # Path to the target file or directory

    # Validate that the input file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file {input_file} does not exist.")
        sys.exit(1)

    # Validate that the target exists
    if not os.path.exists(target):
        print(f"Error: Target {target} does not exist.")
        sys.exit(1)

    # Call the main function to process the input and target
    check_lines_in_target(input_file, target)

# Future enhancements:
# - Add support for inexact string matching (e.g., Levenshtein distance)
# - Implement percentage-based similarity scoring
# - Handle paragraphs that have been manually split into multiple lines
# - Handle smaller text structures like sentences within lengthy paragraphs
# - Handle larger text structures like sections or bulleted lists
# - Generate detailed reports for analysis
