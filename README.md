# nearline

Detect near-duplicate lines in text files using fuzzy matching.

## Features
- Finds pairs of lines with high similarity
- Uses thefuzz for fuzzy string matching
- CLI interface with threshold control
- Fast, simple, and easy to use

## Installation

You can install nearline locally using pip:

```sh
pip install .
```

## Usage

Run nearline from the command line:

```sh
python -m nearline <input_file> [-t THRESHOLD]
```

- `<input_file>`: Path to the text file to analyze
- `-t`, `--threshold`: Similarity threshold (default: 90)

Example:

```sh
python -m nearline data.txt -t 85
```

## Output

The tool prints pairs of near-duplicate lines, sorted by similarity score (highest first):

```
Near-duplicate lines (threshold=90):
Line 2 <-> Line 5 (Score: 100):
  'This is a sample line.'
  'This is a sample line.'

Line 3 <-> Line 7 (Score: 95):
  'Another example.'
  'Another example!'
```

## License
MIT
