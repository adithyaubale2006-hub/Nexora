"""
Text Vectorization Module
=========================
Converts text documents into numerical vectors for ML processing.

Uses TF-IDF (Term Frequency-Inverse Document Frequency) to convert
text into numerical representations that can be compared mathematically.
"""

from sklearn.feature_extraction.text import TfidfVectorizer


def vectorize_text(texts):
    """
    Convert text documents to TF-IDF vectors.
    
    TF-IDF (Term Frequency-Inverse Document Frequency) is a numerical
    statistic that reflects how important a word is to a document in
    a collection of documents.
    
    Args:
        texts (list): List of text strings to vectorize
                     First text should be the resume, rest are job descriptions
    
    Returns:
        tuple: (vectors, vectorizer)
            - vectors: Sparse matrix of TF-IDF features
            - vectorizer: Fitted TfidfVectorizer object
    
    Example:
        >>> texts = ["python java sql", "python django", "javascript react"]
        >>> vectors, vectorizer = vectorize_text(texts)
        >>> print(vectors.shape)
        (3, n_features)  # 3 documents, n unique terms
    
    TF-IDF Parameters:
        - stop_words="english": Removes common words like "the", "is", "and"
        - ngram_range=(1,2): Captures both single words and two-word phrases
                            e.g., "machine" and "machine learning"
        - max_features=5000: Keeps only top 5000 most important features
                            Prevents overfitting and reduces computation
    
    How it works:
        1. TF (Term Frequency): How often a word appears in a document
        2. IDF (Inverse Document Frequency): How unique/rare a word is
        3. TF-IDF = TF * IDF (high score = important and distinctive)
    
    Why this is better than simple word counting:
        - Gives more weight to distinctive terms (e.g., "tensorflow")
        - Reduces weight of common terms (e.g., "experience", "work")
        - Captures context with bigrams (e.g., "machine learning")
    """
    # Create TfidfVectorizer instance with optimized parameters
    vectorizer = TfidfVectorizer(
        stop_words="english",    # Remove common English words
        ngram_range=(1, 2),      # Use 1-word and 2-word phrases
        max_features=5000        # Keep top 5000 features
    )

    # Fit vectorizer to texts and transform to vectors
    # fit_transform does two things:
    # 1. Learn vocabulary from all texts (fit)
    # 2. Convert texts to vectors (transform)
    vectors = vectorizer.fit_transform(texts)

    return vectors, vectorizer