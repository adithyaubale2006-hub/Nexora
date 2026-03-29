"""
Data Loading Module
job title and skills for better matching accuracy.
"""

import pandas as pd


def load_jobs(filepath):
    # Read CSV file into pandas DataFrame
    df = pd.read_csv(filepath)

    # Create combined text field for ML processing
    # Format: "job_title skills"
    # Example: "Software Engineer python, java, data structures"
    df["combined"] = (
        df["job_title"] + " " +
        df["skills"]
    )

    return df