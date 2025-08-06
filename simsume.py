import os
import sys
from rapidfuzz import fuzz  # Import RapidFuzz for string similarity scoring
from colorama import Fore, Style, init  # Import colorama for colored output

# Initialize colorama for cross-platform color support
init(autoreset=True, strip=False)

# Function to normalize whitespace in a string
def normalize_whitespace(text):
    """Normalize whitespace in the text."""
    return ' '.join(text.split())

# Function to get color for percentage based on similarity score
def get_color_for_percentage(percentage):
    """Return ANSI color code based on percentage (0% = red, 100% = green)."""
    if percentage >= 90:
        return Fore.GREEN
    elif percentage >= 80:
        return Fore.LIGHTGREEN_EX
    elif percentage >= 70:
        return Fore.YELLOW
    elif percentage >= 60:
        return Fore.LIGHTYELLOW_EX
    elif percentage >= 50:
        return Fore.LIGHTMAGENTA_EX
    elif percentage >= 40:
        return Fore.MAGENTA
    elif percentage >= 30:
        return Fore.LIGHTRED_EX
    elif percentage >= 20:
        return Fore.RED
    elif percentage >= 10:
        return Fore.LIGHTBLACK_EX
    else:
        return Fore.RED + Style.DIM

# Function to calculate the highest similarity score for a line in a file
def check_line_in_file(line, file_path):
    """Check the highest similarity score of a line in a file. Returns (score, line_number)."""
    max_similarity = 0  # Track the highest similarity score
    best_line_number = 0
    # Normalize whitespace in the input line
    normalized_line = normalize_whitespace(line)
    with open(file_path, 'r', encoding='utf-8') as f:
        for idx, file_line in enumerate(f, 1):
            # Normalize whitespace in the target file line
            normalized_file_line = normalize_whitespace(file_line)
            # Calculate similarity score using RapidFuzz
            similarity = fuzz.ratio(normalized_line, normalized_file_line)
            if similarity > max_similarity:
                max_similarity = similarity
                best_line_number = idx
    return max_similarity, best_line_number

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

                # Get the highest similarity score and line number for the line
                similarity, best_line_number = check_line_in_file(line, target)
                color = get_color_for_percentage(similarity)
                # Output the result for the current line with colored, right-aligned percentage, file, and line number
                print(f"{color}{similarity:>3.0f}%{Style.RESET_ALL} {os.path.basename(target)}:{best_line_number}: {line.rstrip('\r\n')}")

    # Case 2: Target is a directory
    elif os.path.isdir(target):
        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip():  # Print blank lines without comparison
                    print("    : ")
                    continue

                max_similarity = 0  # Track the highest similarity score across all files
                best_file = None
                best_line_number = 0

                # Walk through all files in the directory
                for root, _, files in os.walk(target):
                    for file_name in files:
                        file_path = os.path.join(root, file_name)

                        # Get the highest similarity score and line number for the line in the current file
                        similarity, line_number = check_line_in_file(line, file_path)
                        if similarity > max_similarity:
                            max_similarity = similarity
                            best_file = file_path
                            best_line_number = line_number

                color = get_color_for_percentage(max_similarity)
                # Output the result for the current line with colored, right-aligned percentage, file, and line number
                if best_file:
                    print(f"{color}{max_similarity:>3.0f}%{Style.RESET_ALL} {os.path.basename(best_file)}:{best_line_number}: {line.rstrip('\r\n')}")
                else:
                    print(f"{color}{max_similarity:>3.0f}%{Style.RESET_ALL}: {line.rstrip('\r\n')}")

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
