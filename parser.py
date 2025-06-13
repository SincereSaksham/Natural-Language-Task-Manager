import openai
import os
import json
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")


def extract_task_info(text):
    try:
        # Load prompt template from file
        with open("single_task_extraction_prompt.txt", "r", encoding="utf-8") as f:
            prompt_template = f.read()

        # Inject the input text into the template
        prompt = prompt_template.replace("{text}", text)

        # Make the API call
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        content = response.choices[0].message["content"]
        task_data = json.loads(content)

        return {
            "title": task_data.get("title", text),
            "assignee": task_data.get("assignee", None),
            "due_datetime": task_data.get("due_text", None),
        }

    except Exception as e:
        print("⚠️ GPT Parser failed:", e)
        return {
            "title": text,
            "assignee": None,
            "due_datetime": None,
        }



def extract_transcript_tasks(transcript_text):
    with open('multiple_task_extraction_prompt.txt', 'r', encoding='utf-8') as f:
        prompt_template = f.read()

    prompt = prompt_template.format(transcript_text=transcript_text)

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )
        content = response.choices[0].message["content"]
        tasks = json.loads(content)
        return tasks  # list of dicts

    except Exception as e:
        print("⚠️ GPT multi-task parser failed:", e)
        return []
