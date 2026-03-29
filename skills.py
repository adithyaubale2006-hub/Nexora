"""
Skills Extraction Module
========================
Identifies technical skills mentioned in resumes and job descriptions.

Provides skill gap analysis by comparing skills in resume vs. job requirements.
"""

# ===== SKILLS DATABASE =====
# Predefined list of common technical skills to look for
# This list can be expanded based on industry needs
SKILLS = [
    # Programming Languages
    "python", "java", "c++", "javascript", "typescript", "c#", "ruby", "php", "swift", "kotlin",
    
    # Web Technologies
    "html", "css", "react", "angular", "vue", "node", "express", "django", "flask",
    
    # Databases
    "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch",
    
    # Cloud & DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "jenkins", "git", "linux",
    
    # Data Science & AI
    "machine learning", "deep learning", "data science", "tensorflow", "pytorch",
    "pandas", "numpy", "scikit-learn", "nlp", "computer vision",
    
    # Other Technical Skills
    "api", "rest", "graphql", "microservices", "agile", "scrum",
    
    # Tools & Frameworks
    "figma", "photoshop", "illustrator", "autocad", "solidworks"
]


def extract_skills(text):
    """
    Extract technical skills from text using keyword matching.
    
    Searches for predefined skills in the input text and returns
    all matches found. Uses case-insensitive matching.
    
    Args:
        text (str): Cleaned text to search for skills (resume or job description)
                   Should already be lowercase and cleaned
    
    Returns:
        set: Set of unique skills found in the text
    
    Example:
        >>> text = "experienced with python django and machine learning"
        >>> skills = extract_skills(text)
        >>> print(skills)
        {'python', 'django', 'machine learning'}
        
        >>> resume_skills = extract_skills(resume_text)
        >>> job_skills = extract_skills(job_text)
        >>> missing = job_skills - resume_skills
        >>> print(f"You need to learn: {missing}")
    
    How it works:
        1. Converts text to lowercase
        2. Checks if each skill keyword appears in text
        3. Returns unique set of found skills
    
    Skill Gap Analysis:
        To find missing skills:
        >>> resume_skills = extract_skills(resume)
        >>> job_skills = extract_skills(job_description)
        >>> skills_gap = job_skills - resume_skills
        
    Why use a set?
        - Automatically removes duplicates
        - Efficient set operations (union, intersection, difference)
        - Fast membership testing
    
    Limitations & Future Improvements:
        - Currently uses simple keyword matching
        - Could be improved with:
          * NLP for better skill recognition
          * Synonym matching (e.g., "JS" = "JavaScript")
          * Context awareness (job titles vs. actual skills)
          * Skill level detection (beginner, intermediate, expert)
    """
    # Convert to lowercase for case-insensitive matching
    text = text.lower()
    
    # Use set to store unique skills found
    found = set()

    # Check each skill in our database
    for skill in SKILLS:
        if skill in text:
            found.add(skill)

    return found


def calculate_skill_gap(resume_skills, job_skills):
    """
    Calculate the skill gap between resume and job requirements.
    
    Helper function to identify which skills a candidate is missing
    for a specific job.
    
    Args:
        resume_skills (set): Skills extracted from resume
        job_skills (set): Skills required by the job
    
    Returns:
        dict: Dictionary containing:
            - 'missing': Skills required but not in resume
            - 'matching': Skills present in both
            - 'extra': Skills in resume not required by job
            - 'match_percentage': Percentage of required skills possessed
    
    Example:
        >>> resume = {'python', 'django', 'sql', 'javascript'}
        >>> job = {'python', 'django', 'docker', 'kubernetes'}
        >>> gap = calculate_skill_gap(resume, job)
        >>> print(gap)
        {
            'missing': {'docker', 'kubernetes'},
            'matching': {'python', 'django'},
            'extra': {'sql', 'javascript'},
            'match_percentage': 50.0
        }
    
    Usage in application:
        This function helps users understand:
        1. What skills they need to learn (missing)
        2. What qualifications they already have (matching)
        3. Additional skills they bring (extra)
        4. Overall fit for the position (match_percentage)
    """
    missing = job_skills - resume_skills
    matching = resume_skills & job_skills
    extra = resume_skills - job_skills
    
    # Calculate match percentage
    if len(job_skills) > 0:
        match_pct = (len(matching) / len(job_skills)) * 100
    else:
        match_pct = 0.0
    
    return {
        'missing': missing,
        'matching': matching,
        'extra': extra,
        'match_percentage': round(match_pct, 1)
    }