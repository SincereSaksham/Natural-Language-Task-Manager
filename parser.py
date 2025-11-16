import os
import json
import re
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()


def safe_json_extract(response_text):
    """
    Extract clean JSON from Gemini output even if extra text, markdown,
    explanation, or code-block is added.
    """

    # Remove markdown code fences
    response_text = re.sub(r"```(?:json)?", "", response_text).replace("```", "").strip()

    # Try direct JSON load first
    try:
        return json.loads(response_text)
    except:
        pass

    # Extract JSON using regex
    json_match = re.search(r"\{[\s\S]*\}", response_text)
    if json_match:
        try:
            return json.loads(json_match.group(0))
        except:
            pass

    # Extract list-style JSON
    list_match = re.search(r"\[[\s\S]*\]", response_text)
    if list_match:
        try:
            return json.loads(list_match.group(0))
        except:
            pass

    print("❌ Could not parse JSON:", response_text)
    return {}


def extract_task_info(text):
    """Extract a single task using Gemini."""
    try:
        with open("single_task_extraction_prompt.txt", "r", encoding="utf-8") as f:
            prompt_template = f.read()

        prompt = prompt_template.replace("{text}", text)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={"temperature": 0.1}
        )

        task = safe_json_extract(response.text)

        return {
            "title": task.get("title", text),
            "assignee": task.get("assignee") or "",
            "due_text": task.get("due_text") or task.get("due_datetime"),
            "priority": task.get("priority", "P3")
        }

    except Exception as e:
        print("⚠️ Single task parsing failed:", e)
        return {
            "title": text,
            "assignee": "",
            "due_text": None,
            "priority": "P3"
        }


def extract_transcript_tasks(transcript_text):
    """Extract multiple tasks from transcript."""
    try:
        with open("multiple_task_extraction_prompt.txt", "r", encoding="utf-8") as f:
            template = f.read()

        prompt = template.replace("{transcript_text}", transcript_text)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={"temperature": 0.2}
        )

        raw = safe_json_extract(response.text)

        cleaned = []
        for t in raw:
            cleaned.append({
                "title": t.get("title", ""),
                "assignee": t.get("assignee") or "",
                "due_text": t.get("due_text") or t.get("due_datetime"),
                "priority": t.get("priority", "P3")
            })

        return cleaned

    except Exception as e:
        print("⚠️ Transcript parsing failed:", e)
        return []
