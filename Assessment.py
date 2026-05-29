# pythonAssessment.py
# Text Analysis Functions for NLP News Article Processing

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
    total_length = 0
    for word in words:
        total_length += len(word)
    
    # Calculate average
    average_length = total_length / len(words)
    
    return average_length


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
    filtered_paragraphs = []
    for p in paragraphs:
        if p.strip():
            filtered_paragraphs.append(p)
    
    if not filtered_paragraphs:
        return 1
    
    return len(filtered_paragraphs)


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
    filtered_sentences = []
    for s in sentences:
        if s.strip():
            filtered_sentences.append(s)
    
    if not filtered_sentences:
        return 1
    
    return len(filtered_sentences)
