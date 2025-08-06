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

# Function to get all files from a path (file or directory)
def get_files_from_path(path):
    """Get a list of all files from a path. If path is a file, return [path]. If directory, return all files."""
    if os.path.isfile(path):
        return [path]
    elif os.path.isdir(path):
        files = []
        for root, _, file_names in os.walk(path):
            for file_name in file_names:
                files.append(os.path.join(root, file_name))
        return files
    else:
        return []

# Function to calculate the highest similarity score for a line in a file
def check_line_in_file(line, file_path):
    """Check the highest similarity score of a line in a file. Returns (score, line_number)."""
    max_similarity = 0  # Track the highest similarity score
    best_line_number = 0
    # Normalize whitespace in the input line
    normalized_line = normalize_whitespace(line)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for idx, file_line in enumerate(f, 1):
                # Normalize whitespace in the target file line
                normalized_file_line = normalize_whitespace(file_line)
                # Calculate similarity score using RapidFuzz
                similarity = fuzz.ratio(normalized_line, normalized_file_line)
                if similarity > max_similarity:
                    max_similarity = similarity
                    best_line_number = idx
    except (UnicodeDecodeError, PermissionError):
        # Skip files that can't be read
        pass
    return max_similarity, best_line_number

# Function to process lines from an input file against target files
def check_lines_in_target(input_path, target_path):
    """Check each line in the input file(s) against the target file(s) or directory."""

    # Get all input and target files
    input_files = get_files_from_path(input_path)
    target_files = get_files_from_path(target_path)

    if not input_files:
        print(f"Error: No readable files found in input {input_path}")
        sys.exit(1)

    if not target_files:
        print(f"Error: No readable files found in target {target_path}")
        sys.exit(1)

    # Process each input file
    for input_file in input_files:
        # If processing multiple input files, show which file we're processing
        if len(input_files) > 1:
            print(f"\n=== {os.path.basename(input_file)} ===\n")

        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if not line.strip():  # Print blank lines without comparison
                        print("    : ")
                        continue

                    max_similarity = 0  # Track the highest similarity score across all target files
                    best_file = None
                    best_line_number = 0

                    # Check the line against all target files
                    for target_file in target_files:
                        similarity, line_number = check_line_in_file(line, target_file)
                        if similarity > max_similarity:
                            max_similarity = similarity
                            best_file = target_file
                            best_line_number = line_number

                    color = get_color_for_percentage(max_similarity)
                    # Output the result for the current line with colored, right-aligned percentage, file, and line number
                    if best_file:
                        print(f"{color}{max_similarity:>3.0f}%{Style.RESET_ALL} {os.path.basename(best_file)}:{best_line_number}: {line.rstrip('\r\n')}")
                    else:
                        print(f"{color}{max_similarity:>3.0f}%{Style.RESET_ALL}: {line.rstrip('\r\n')}")

        except (UnicodeDecodeError, PermissionError):
            print(f"Error: Could not read input file {input_file}")
            continue

# Entry point of the script
if __name__ == "__main__":
    # Ensure the correct number of arguments are provided
    if len(sys.argv) != 3:
        print("Usage: python simsume.py <input_file_or_directory> <target_file_or_directory>")
        sys.exit(1)

    input_path = sys.argv[1]  # Path to the input file or directory
    target_path = sys.argv[2]  # Path to the target file or directory

    # Validate that the input exists
    if not os.path.exists(input_path):
        print(f"Error: Input {input_path} does not exist.")
        sys.exit(1)

    # Validate that the target exists
    if not os.path.exists(target_path):
        print(f"Error: Target {target_path} does not exist.")
        sys.exit(1)

    # Call the main function to process the input and target
    check_lines_in_target(input_path, target_path)

# Future enhancements:
# - Handle paragraphs that have been manually split into multiple lines
# - Handle smaller text structures like sentences within lengthy paragraphs
# - Handle larger text structures like sections or bulleted lists
# - Generate detailed reports for analysis
