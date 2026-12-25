# GenAI Smart Study & Quiz Assistant

A Python-powered **Generative AI application** built using the **Google GenAI SDK (`gemini-2.5-flash`)** that transforms raw study notes or technical articles into structured summaries, key terminology glossaries, and self-assessment quizzes.

## Key Features
* **Automated Summarization:** Condenses lengthy notes into 3 clear bullet points.
* **Concept Extraction:** Identifies core technical terms and explains them in plain language.
* **Dynamic Quiz Generation:** Creates multiple-choice questions (MCQs) with answer keys for active recall.
* **Structured Prompt Engineering:** Uses role-based system instructions for consistent, well-formatted LLM outputs.

## Project Structure
* `study_assistant.py` — Core Python script integrating the Gemini API and prompt templates.
* `requirements.txt` — Required Python dependencies (`google-genai`, `python-dotenv`).

## Setup & Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your API key:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
3. Run the assistant:
   ```bash
   python study_assistant.py
   ```
