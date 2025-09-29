# Word Count Tool (CLI)

Analyze a text file for basic statistics and top word frequencies.

## Features
- Counts lines, words, and characters
- Shows the top 5 most common words
- Simple formatted console output

## Requirements
- Python 3.8+
- No external libraries required (uses `collections.Counter`)

## Run
```bash
python3 word_count_tool.py
```

## Usage
1. Enter an existing filename when prompted.
2. The tool will display counts and the top 5 words.

## Example Session
```
Enter filename: demo.txt

========================================
           File Analysis Results         
========================================
Lines                : 12
Words                : 86
Characters           : 478
========================================
        Top 5 Most Common Words         
========================================
Word                 Frequency          
----------------------------------------
lorem                9                   
ipsum                8                   
...
========================================
```

## Project Structure
- `word_count_tool.py`: CLI and analysis logic
- `demo.txt`: Example file (optional)
