# Simsume

A tool to score how well lines of text are preserved in another corpus.

## Overview

Simsume is a Python CLI tool designed to compare the contents of an input file against a target file or directory. It evaluates how well the lines of text in the input file are represented in the target, even if the lines have been rearranged, reformatted, or split across multiple files. This makes it particularly useful for scenarios where content has been migrated or transformed, such as converting documents to a wiki or other structured formats.

## Usage

### Installation and running

Clone the repository:

```bash
git clone https://github.com/rriegs/simsume.git
cd simsume
python simsume.py <input_file> <target_file_or_directory>
```

- `<input_file>`: The file containing lines to check.
- `<target_file_or_directory>`: The file or directory to compare against.

### Example

Consider an input file `input.md` and directory `target_dir` defined:

```bash
cat > input.md << EOF
This is a test line.
Another line to check.
Yet something else.
EOF

mkdir target_dir

cat > target_dir/file1.md << EOF
This is a test line.
Some unrelated content.
EOF

cat > target_dir/file2.md << EOF
Another line to check.
Completely different content.
EOF
```

To check how well the lines in `input.md` are represented in `target_dir`, run:

```bash
python simsume.py input.md target_dir
```

This produces the output:

```plaintext
100%: This is a test line.
100%: Another line to check.
  0%: Yet something else.
```

## License

This project is licensed under the MIT License. See the LICENSE file for details.
