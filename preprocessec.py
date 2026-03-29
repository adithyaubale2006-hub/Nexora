"""
Text Preprocessing Module
"""

import re  # Regular expressions for pattern matching


def clean_text(text):
    # Step 1: Convert to lowercase
    # ML treats "Python" and "python" as different words, so we standardize
    text = text.lower()

    # Step 2: Remove numbers and special characters, but KEEP spaces
    # Pattern: [^a-zA-Z\s] means "anything that's NOT a letter or space"
    # re.sub() replaces matches with empty string
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Step 3: Remove extra spaces
    # \s+ matches one or more whitespace characters
    # Replace with single space, then trim ends
    text = re.sub(r'\s+', ' ', text).strip()

    return text