"""
Recommendation Engine Module
============================
Calculates similarity between resume and job descriptions.

Uses cosine similarity to measure how closely a resume matches
each job in the database.
"""

from sklearn.metrics.pairwise import cosine_similarity


def recommend(resume_vector, job_vectors):
    """
    Calculate similarity scores between resume and job descriptions.
    
    Uses cosine similarity to measure the angle between vectors.
    The smaller the angle, the more similar the documents.
    
    Args:
        resume_vector: TF-IDF vector of the user's resume (shape: 1 x features)
        job_vectors: TF-IDF vectors of all job descriptions (shape: n_jobs x features)
    
    Returns:
        numpy.ndarray: Array of similarity scores (shape: 1 x n_jobs)
                      Each score is between 0 and 1, where:
                      - 1.0 = Perfect match (identical documents)
                      - 0.8-0.99 = Very strong match
                      - 0.6-0.79 = Good match
                      - 0.4-0.59 = Moderate match
                      - 0.0-0.39 = Weak match
    
    Example:
        >>> resume_vec = vectorizer.transform(["python django sql"])
        >>> job_vecs = vectorizer.transform([
        ...     "python django rest api",
        ...     "javascript react node",
        ...     "java spring hibernate"
        ... ])
        >>> scores = recommend(resume_vec, job_vecs)
        >>> print(scores)
        [[0.85, 0.12, 0.08]]  # Best match is first job
    
    How Cosine Similarity Works:
        - Treats documents as vectors in high-dimensional space
        - Measures the angle between vectors
        - Formula: cos(θ) = (A · B) / (||A|| * ||B||)
        - Value range: 0 (completely different) to 1 (identical)
    
    Why cosine similarity?
        - Ignores document length (focuses on content similarity)
        - Works well with sparse TF-IDF vectors
        - Fast computation even with thousands of jobs
        - Industry standard for text similarity
    
    Real-world interpretation:
        - 85% match means resume shares 85% of important terms with job
        - Higher scores indicate better skill/experience alignment
        - Used to rank jobs from best to worst match
    """
    # Calculate cosine similarity between resume and all jobs
    # Returns a 2D array with similarity scores
    scores = cosine_similarity(resume_vector, job_vectors)
    
    return scores