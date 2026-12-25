import os
from google import genai

# Initialize Gemini Client (reads GEMINI_API_KEY from environment)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def generate_study_guide(notes_text: str) -> str:
    """Uses Gemini LLM to summarize study notes and create practice MCQs."""
    prompt = f"""
    You are an expert academic tutor. Analyze the following study notes and provide:
    1. A concise 3-bullet executive summary.
    2. Top 3 key technical terms with simple definitions.
    3. Two multiple-choice practice questions (with answers at the bottom).

    Study Notes:
    {notes_text}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text

if __name__ == "__main__":
    sample_notes = """
    Exploratory Data Analysis (EDA) is the critical first step in any data science workflow.
    It involves summarizing main characteristics of a dataset using statistical graphics and
    summary metrics. Key tasks include handling missing values, detecting outliers, checking
    data distributions, and identifying correlations between variables before building machine
    learning models.
    """

    if not os.environ.get("GEMINI_API_KEY"):
        print("Error: Please set your GEMINI_API_KEY environment variable first.")
    else:
        print("=== GENERATING AI STUDY GUIDE ===\n")
        output = generate_study_guide(sample_notes)
        print(output)
