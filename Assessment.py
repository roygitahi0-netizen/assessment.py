# pythonAssessment.py
# Natural Language Processing - News Article Text Analysis Tool
# Author: Tech Startup NLP Team
# Description: Performs various text analysis tasks on news articles

import re
import string

# ============================================
# FUNCTION 1: Count Specific Word
# ============================================

def count_specific_word(text, search_word):
    """
    Counts the number of occurrences of a specific word in the text.
    
    Args:
        text (str): The text to search through
        search_word (str): The word to count
    
    Returns:
        int: Number of occurrences (case-insensitive)
    """
    if not text or not search_word:
        return 0
    
    # Convert to lowercase for case-insensitive search
    text_lower = text.lower()
    search_word_lower = search_word.lower()
    
    # Use regex to find whole words only (not partial matches)
    pattern = r'\b' + re.escape(search_word_lower) + r'\b'
    matches = re.findall(pattern, text_lower)
    
    return len(matches)


# ============================================
# FUNCTION 2: Identify Most Common Word
# ============================================

def identify_most_common_word(text):
    """
    Identifies the most common word in the text.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        str: Most common word, or None if text is empty
    """
    if not text or text.strip() == "":
        return None
    
    # Remove punctuation and special characters
    translator = str.maketrans('', '', string.punctuation)
    cleaned_text = text.translate(translator)
    
    # Split into words and convert to lowercase
    words = cleaned_text.lower().split()
    
    if not words:
        return None
    
    # Count word frequencies
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    
    # Find the word with maximum count
    most_common = max(word_counts, key=word_counts.get)
    
    return most_common


# ============================================
# FUNCTION 3: Calculate Average Word Length
# ============================================

def calculate_average_word_length(text):
    """
    Calculates the average length of words in the text.
    Excludes punctuation marks and special characters.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        float: Average word length, or 0 if text is empty
    """
    if not text or text.strip() == "":
        return 0.0
    
    # Remove punctuation and special characters
    translator = str.maketrans('', '', string.punctuation)
    cleaned_text = text.translate(translator)
    
    # Split into words
    words = cleaned_text.split()
    
    if not words:
        return 0.0
    
    # Calculate total length of all words
    total_length = sum(len(word) for word in words)
    
    # Calculate average
    average_length = total_length / len(words)
    
    return round(average_length, 2)


# ============================================
# FUNCTION 4: Count Paragraphs
# ============================================

def count_paragraphs(text):
    """
    Counts the number of paragraphs in the text.
    Paragraphs are defined by empty lines between blocks of text.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        int: Number of paragraphs, or 1 if text is empty
    """
    if not text or text.strip() == "":
        return 1
    
    # Split by double newlines (empty lines)
    paragraphs = re.split(r'\n\s*\n', text.strip())
    
    # Filter out empty paragraphs
    paragraphs = [p for p in paragraphs if p.strip()]
    
    return len(paragraphs) if paragraphs else 1


# ============================================
# FUNCTION 5: Count Sentences
# ============================================

def count_sentences(text):
    """
    Counts the number of sentences in the text.
    Sentences are defined by punctuation marks (., !, ?).
    
    Args:
        text (str): The text to analyze
    
    Returns:
        int: Number of sentences, or 1 if text is empty
    """
    if not text or text.strip() == "":
        return 1
    
    # Split by sentence-ending punctuation
    sentences = re.split(r'[.!?]+', text)
    
    # Filter out empty strings
    sentences = [s.strip() for s in sentences if s.strip()]
    
    return len(sentences) if sentences else 1


# ============================================
# MAIN FUNCTION - User Interface
# ============================================

def main():
    """
    Main function to run the text analysis tool.
    Provides user interface and displays results.
    """
    print("=" * 60)
    print("NEWS ARTICLE TEXT ANALYSIS TOOL")
    print("=" * 60)
    print("\nEnter the news article text below.")
    print("Press Enter twice on a blank line when finished.\n")
    
    # Collect multi-line input
    lines = []
    while True:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    
    article_text = "\n".join(lines).strip()
    
    if not article_text:
        print("\nNo text entered. Exiting program.")
        return
    
    print("\n" + "=" * 60)
    print("ANALYSIS RESULTS")
    print("=" * 60)
    
    # Task 1: Count specific word
    print("\n--- WORD COUNT ANALYSIS ---")
    search_word = input("Enter a word to count its occurrences: ").strip()
    word_count = count_specific_word(article_text, search_word)
    print(f"Number of times '{search_word}' appears: {word_count}")
    
    # Task 2: Most common word
    most_common = identify_most_common_word(article_text)
    print(f"\n--- MOST COMMON WORD ---")
    if most_common:
        print(f"Most common word: '{most_common}'")
    else:
        print("Unable to identify most common word.")
    
    # Task 3: Average word length
    avg_length = calculate_average_word_length(article_text)
    print(f"\n--- AVERAGE WORD LENGTH ---")
    print(f"Average word length: {avg_length} characters")
    
    # Task 4: Count paragraphs
    paragraph_count = count_paragraphs(article_text)
    print(f"\n--- PARAGRAPH COUNT ---")
    print(f"Number of paragraphs: {paragraph_count}")
    
    # Task 5: Count sentences
    sentence_count = count_sentences(article_text)
    print(f"\n--- SENTENCE COUNT ---")
    print(f"Number of sentences: {sentence_count}")
    
    print("\n" + "=" * 60)
    print("Analysis complete. Thank you for using the tool!")
    print("=" * 60)


# ============================================
# TEST FUNCTIONS (For debugging)
# ============================================

def run_tests():
    """
    Test function to verify all edge cases.
    """
    print("Running tests...\n")
    
    # Test empty string
    assert count_specific_word("", "test") == 0
    assert identify_most_common_word("") is None
    assert calculate_average_word_length("") == 0.0
    assert count_paragraphs("") == 1
    assert count_sentences("") == 1
    
    # Test sample text
    sample_text = """This is a sample news article. It contains multiple sentences! Does it work?
    
    Yes, it works perfectly. The second paragraph has more content."""
    
    print(f"Sample word count ('sample'): {count_specific_word(sample_text, 'sample')}")
    print(f"Most common word: {identify_most_common_word(sample_text)}")
    print(f"Average word length: {calculate_average_word_length(sample_text)}")
    print(f"Paragraph count: {count_paragraphs(sample_text)}")
    print(f"Sentence count: {count_sentences(sample_text)}")
    
    print("\nAll tests completed!")


# ============================================
# SCRIPT ENTRY POINT
# ============================================

if __name__ == "__main__":
    # Uncomment the line below to run tests
    # run_tests()
    
    # Run main program
    main()