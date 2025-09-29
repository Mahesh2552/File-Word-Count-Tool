import os
from collections import Counter

# ------------------------------------------------
# Function to perform word count and file analysis
# ------------------------------------------------
def word_count(filename):
    """
    Analyze a text file to count:
    - Number of lines
    - Number of words
    - Number of characters
    - Top 5 most common words
    Display results in a structured format.
    """
    try:
        # Open the file and read content
        with open(filename, "r") as file:
            text = file.read().lower()  # Uniform lowercase for counting

        # Split text into lines and words
        lines = text.splitlines()
        words = text.split()
        characters = len(text)

        # Display basic statistics in structured format
        print("\n" + "="*40)
        print(f"{'File Analysis Results':^40}")
        print("="*40)
        print(f"{'Lines':<20}: {len(lines)}")
        print(f"{'Words':<20}: {len(words)}")
        print(f"{'Characters':<20}: {characters}")
        print("="*40)

        # Word frequency analysis using Counter
        word_freq = Counter(words)
        print(f"{'Top 5 Most Common Words':^40}")
        print("="*40)
        print(f"{'Word':<20} {'Frequency':<20}")
        print("-"*40)
        for word, count in word_freq.most_common(5):
            print(f"{word:<20} {count:<20}")
        print("="*40)

    except Exception as e:
        print(f"An error occurred: {e}")


# Main function
def main():
    """
    Prompt the user for a filename and run the word count analysis.
    Ensures the filename exists before proceeding.
    """
    # Ask for filename until a valid file is provided
    while True:
        filename = input("Enter filename: ").strip()
        if os.path.isfile(filename):
            break
        else:
            print(f"File '{filename}' does not exist. Please enter a valid filename.")

    # Run the word count analysis
    word_count(filename)


# Starter function
if __name__ == "__main__":
    main()
