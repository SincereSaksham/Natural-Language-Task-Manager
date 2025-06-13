import openai
import os
import json
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")


def extract_task_info(text):
    prompt = f"""
You are a smart assistant that extracts structured task information from natural language input.

Extract the following fields from this input:
- title: What the task is about (short and clear)
- assignee: The name of the person to whom the task is assigned (just the first name)
- due_text: Due date/time exactly as mentioned (e.g., "tomorrow 5pm", "20th June 11pm")

Example input:  
"Finish landing page Aman by 11pm 20th June P1"

Expected JSON output:
{{
  "title": "Finish landing page",
  "assignee": "Aman",
  "due_text": "20th June 11pm"
}}

Now extract from:
"{text}"

Respond only with valid JSON.
"""



    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        content = response.choices[0].message["content"]

        # Parse GPT response into a Python dictionary
        task_data = json.loads(content)

        return {
            "title": task_data.get("title", text),
            "assignee": task_data.get("assignee", None),
            "due_datetime": task_data.get("due_text", None),  # string format
        }

    except Exception as e:
        print("⚠️ GPT Parser failed:", e)
        return {
            "title": text,
            "assignee": None,
            "due_datetime": None,
            "priority": "P3"
        }
