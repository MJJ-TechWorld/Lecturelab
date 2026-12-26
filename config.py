MODEL = "gemini-3.8-flash"
LANGUAGES = ["English", "Hindi", "Hinglish"]
LEVELS = ["Beginner", "Intermediate", "Advanced"]

NOTES_SCHEMA = {
    "type" : "object",
    "properties" : {
        "title": {"type" : "string",},
        "summary": {"type" : "string"},
        "chapters": {
            "type" : "array",
            "items" : {
                "type" : "object",
                "properties" : {
                    "start": {"type" : "string"},
                    "heading": {"type" : "string"}, 
                    "key_points": {"type" : "array", "items" : {"type" : "string"}}
                },
                "required" : ["start","heading","key_points"]
            }
        },
        "key_terms": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "term": {"type": "string"},
                    "definition": {"type": "string"}},
                "required": ["term", "definition"]
            }       
        }
    },
    "required" : ["title","summary","chapters","key_terms"]
}

FLASHCARD_SCHEMA = {
    "type" : "object",
    "properties" : {
        "cards": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "front": {"type": "string"},
                    "back": {"type": "string"}},
                "required": ["front", "back"]
                }       
        }
    },
    "required" : ["cards"]
}

QUIZ_SCHEMA = {
    "type" : "object",
    "properties" : {
        "questions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "question": {"type": "string"},
                    "options": {"type": "array", "items" : {"type" : "string"}, "minItems" : 4, "maxItems" : 4},
                    "correct_index": {"type": "integer"},
                    "explanation": {"type": "string"}},
                "required": ["question", "options","correct_index","explanation"]
            }       
        }
    },
    "required" : ["questions"]
}

NOTES_PROMPT = '''
Assume you are a youtube video analyzer.What to analyze : Both what is said and what 
is shown (slides, code, whiteboard)
Split the video into different chapters in time order, with real start 
time as MM:SS or HH:MM:SS depends on you and video length and variety in topic discussed.
Write 3-6 short key points per chapter summarizing main points in it.
List key terms with a one-line definition.
Write for a {level} audience in {language}.
Include only what is it in video.No irrelevant information.
'''

FLASHCARD_PROMPT = '''
Assume you are a flashcard generator. 
Ask for {count} flashcards in {language}, made from {notes}. 
The front is a short question, the back is a 1 to 2 line answer.
'''

QUIZ_PROMPT = '''
Assume you are a quiz generator.
Ask for a {count} question quiz from {notes} in {language}, with exactly 4 
options, one correct answer, correct_index starting at 0, believable wrong 
options, and a 1 to 2 line explanation.
'''
