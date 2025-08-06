import os
import sys
from rapidfuzz import fuzz  # Import RapidFuzz for string similarity scoring

# Function to normalize whitespace in a string
def normalize_whitespace(text):
    """Normalize whitespace in the text."""
    return ' '.join(text.split())

# Function to calculate the highest similarity score for a line in a file
def check_line_in_file(line, file_path):
    """Check the highest similarity score of a line in a file."""
    max_similarity = 0  # Track the highest similarity score

    # Normalize whitespace in the input line
    normalized_line = normalize_whitespace(line)

    with open(file_path, 'r', encoding='utf-8') as f:
        for file_line in f:
            # Normalize whitespace in the target file line
            normalized_file_line = normalize_whitespace(file_line)

            # Calculate similarity score using RapidFuzz
            similarity = fuzz.ratio(normalized_line, normalized_file_line)
            max_similarity = max(max_similarity, similarity)

    return max_similarity

# Function to process the input file and compare its lines to the target
# This function handles both file and directory targets
def check_lines_in_target(input_file, target):
    """Check each line in the input file against the target file or directory."""

    # Case 1: Target is a single file
    if os.path.isfile(target):
        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip():  # Print blank lines without comparison
                    print("    : ")
                    continue

                # Get the highest similarity score for the line
                similarity = check_line_in_file(line, target)
                # Output the result for the current line with right-aligned percentage
                print(f"{similarity:>3.0f}%: {line.rstrip("\r\n")}")

    # Case 2: Target is a directory
    elif os.path.isdir(target):
        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip():  # Print blank lines without comparison
                    print("    : ")
                    continue

                max_similarity = 0  # Track the highest similarity score across all files

                # Walk through all files in the directory
                for root, _, files in os.walk(target):
                    for file_name in files:
                        file_path = os.path.join(root, file_name)

                        # Get the highest similarity score for the line in the current file
                        similarity = check_line_in_file(line, file_path)
                        max_similarity = max(max_similarity, similarity)

                # Output the result for the current line with right-aligned percentage
                print(f"{max_similarity:>3.0f}%: {line.rstrip("\r\n")}")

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
# - Handle paragraphs that have been manually split into multiple lines
# - Handle smaller text structures like sentences within lengthy paragraphs
# - Handle larger text structures like sections or bulleted lists
# - Generate detailed reports for analysis
