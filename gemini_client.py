from google import genai
import os
import json
import time
from dotenv import load_dotenv
from config import *
import streamlit as st

def get_client():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        try:
            api_key = st.secrets.get("GEMINI_API_KEY")
        except Exception:
            api_key = None
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

def video_part(youtube_link):
    return {"type": "video", "uri": str(youtube_link)}

def call_gemini(client, contents, log, step, schema=None):
    start = time.time()

    if schema is None:
        interaction = client.interactions.create(
        model=MODEL,
        input=contents)
        result = interaction.output_text
    else:
        interaction = client.interactions.create(
        model=MODEL,
        input=contents,
        response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": schema})
        result = json.loads(interaction.output_text)

    seconds = round(time.time() - start, 2)

    usage = getattr(interaction, "usage", None)
    log.append({
        "step": step,
        "seconds": seconds,
        "input_tokens": getattr(usage, "total_input_tokens", 0) or 0,
        "output_tokens": getattr(usage, "total_output_tokens", 0) or 0,
    })

    return result

def extract_notes(client, youtube_link, level, language, log):
    prompt = NOTES_PROMPT.format(level=level, language=language)
    input_list=[video_part(youtube_link),{"type" : "text", "text" : prompt}]

    return call_gemini(client, input_list, log, "notes", NOTES_SCHEMA)

def make_flashcards(client, notes, count, language, log):
    notes_text = json.dumps(notes)
    prompt = FLASHCARD_PROMPT.format(count=count, language=language, notes=notes_text)
    result = call_gemini(client,prompt, log, "flashcards", FLASHCARD_SCHEMA)

    return result["cards"]

def make_quiz(client, notes, count, language, log):
    notes_text = json.dumps(notes)
    prompt = QUIZ_PROMPT.format(count=count, language=language, notes=notes_text)
    result = call_gemini(client,prompt, log, "quiz", QUIZ_SCHEMA)

    return result["questions"]