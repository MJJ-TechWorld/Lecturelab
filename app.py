import streamlit as st
from config import *
from gemini_client import *
from helpers import *

initial_state = {
    "link":None,
    "notes":None,
    "cards": None,
    "card_pos":0,
    "flipped": False,
    "quiz": None,
    "quiz_problems":[],
    "quiz_submitted":False,
    "log":[] 
}

def init_state():

    for key, value in initial_state.items():
        if key not in st.session_state:
            if type(value) == list: 
                st.session_state[key] = value.copy()           
            else :
                st.session_state[key] = value
                
def reset_state():

    for key, value in initial_state.items():
        if type(value) == list: 
            st.session_state[key] = value.copy()           
        else :
            st.session_state[key] = value
        st.rerun()

def show_input_screen(client,level, language):

    link = st.text_input("Paste YouTube link here")

    left, center, right = st.columns([1, 1, 1])
    with center:
        if st.button("Build Study Kit", type="primary", icon="🛠️", use_container_width=True, help="Paste a public YouTube link. Processing can take a minute."):
            if client is None:
                st.error("API key missing. Add GEMINI_API_KEY to your .env file.")
                return
            ID = youtube_id(link)
            if ID is None:
                st.error("That doesn't look like a YouTube video link.")
                return
            st.session_state.link = f"https://www.youtube.com/watch?v={ID}"

            with st.spinner("Watching the lecture..."):
                result = extract_notes(client, st.session_state.link, level, language, st.session_state.log)
                st.session_state.notes = result
                st.rerun()

    if client is None:
        return "API key missing. Add GEMINI_API_KEY to your .env file."
    if client is None:
        return "That doesn't look like a YouTube video link."

st.set_page_config(
    page_title="lecturelab",
    page_icon="🎓",
    layout="wide"
)

init_state()
client = get_client()

st.title(" :violet[Welcome to] :red[Lecture]:green[Lab] 🎓")
st.markdown("---")

st.write(":orange[LectureLab transforms any YouTube lecture into a vivid, interactive study kit, complete with chapter-by-chapter insights, luminous flashcards, and a self-grading quiz that makes learning unforgettable. It's an exquisitely intelligent tutor that turns hours of passive viewing into lasting, actionable mastery.]")

st.sidebar.title("Settings")
language = st.sidebar.selectbox("Select Language", LANGUAGES)
level = st.sidebar.selectbox("Select Level", LEVELS)
flashcard = st.sidebar.slider("Flashcards", min_value=5, max_value=20, value= 10)
quiz = st.sidebar.slider("Quiz questions",min_value=3, max_value=15, value=5)
if st.sidebar.button("New video", type="primary", icon="▶️", use_container_width=True):
    reset_state()

st.space()
st.space()

if st.session_state.notes is None:
    show_input_screen(client, level, language)

# What the user sees:
# • A Generate flashcards button, until cards exist
# • One card at a time in a box, with Card 3 of 10 · QUESTION (or ANSWER) above it
# • Two buttons in a row:
# Button What it does
# Flip switches between front and back
# Next goes to the next card, showing its front
# Steps:
# 1. If cards is None, show the Generate button. On click, call make_flashcards(), store the list, and
# rerun
# 2. Pick the card with cards[card_pos % len(cards)], so after the last card it loops back to the
# first
# 3. Show the front or back depending on flipped
# 4. Next adds 1 to card_pos and sets flipped back to False
# TIP
# Use st.columns(2) for the button row, and give each button an on_click function

def show_flashcards_tab(client, count, language):
    if st.session_state.cards is None:
        if st.button("Generate flashcards", type="primary", icon=":material/school:", use_container_width=True):
            with st.spinner("Generating flashcards..."):
                cards = make_flashcards(client, st.session_state.notes, count, language, st.session_state.log)
                st.session_state.cards = cards
                st.rerun()

    if "card_pos" not in st.session_state:
        st.session_state.card_pos = 0
    if "flipped" not in st.session_state:
        st.session_state.flipped = False

    total = len(st.session_state.cards)
    card = st.session_state.cards[st.session_state.card_pos % total]

    st.title(":blue[Flashcards]")
    st.caption(f"Card {st.session_state.card_pos % total + 1} of {total}")

    with st.container(border=True, height=250):
        if st.session_state.flipped:
            st.success(f"**Answer:** {card['back']}")
        else:
            st.info(f"**Question:** {card['front']}")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Flip", type="primary", icon=":material/flip:", width="stretch"):
            st.session_state.flipped = not st.session_state.flipped
            st.rerun()

    with col2:
        if st.button("Next", icon=":material/arrow_forward:", width="stretch"):
            st.session_state.card_pos += 1
            st.session_state.flipped = False
            st.rerun()


import streamlit as st

def make_quiz():
    # Replace this function with your own quiz generator (e.g. an AI call) later.
    return [
        {"q": "What is the SI unit of force?",
         "opts": ["Joule", "Newton", "Watt", "Pascal"],
         "a": "Newton",
         "exp": "Force is measured in newtons (N), where 1 N = 1 kg·m/s²."},
        {"q": "What is Ohm's law?",
         "opts": ["V = I × R", "F = m × a", "P = V × I", "E = m × c²"],
         "a": "V = I × R",
         "exp": "Ohm's law states that voltage equals current times resistance."},
        {"q": "What is a semiconductor?",
         "opts": ["A perfect conductor", "A material between conductor and insulator",
                  "A perfect insulator", "A vacuum tube"],
         "a": "A material between conductor and insulator",
         "exp": "Its conductivity lies between metals and insulators, and it can be controlled by doping."},
        {"q": "Which component stores electrical charge?",
         "opts": ["Resistor", "Capacitor", "Inductor", "Diode"],
         "a": "Capacitor",
         "exp": "A capacitor stores charge between two conductive plates separated by an insulator."},
        {"q": "What does a BJT amplify?",
         "opts": ["Voltage or current", "Frequency only", "Temperature", "Light"],
         "a": "Voltage or current",
         "exp": "A bipolar junction transistor amplifies voltage or current using a small input signal."},
    ]


st.title(":blue[Quiz] :material/quiz:")

if st.session_state.quiz is None:
    if st.button("Generate quiz", type="primary", icon=":material/auto_awesome:"):
        st.session_state.quiz = make_quiz()
        st.rerun()

else:
    quiz = st.session_state.quiz

    if not st.session_state.submitted:
        with st.form("quiz_form"):
            for i, item in enumerate(quiz):
                st.markdown(f"**{i + 1}. {item['q']}**")
                st.radio("Choose one", item["opts"], index=None,
                         key=f"q{i}", label_visibility="collapsed")
            if st.form_submit_button("Submit answers", type="primary", icon=":material/check:"):
                st.session_state.submitted = True
                st.rerun()

    else:
        score = 0
        for i, item in enumerate(quiz):
            answer = st.session_state.get(f"q{i}")
            correct = answer == item["a"]
            score += correct

            st.markdown(f"**{i + 1}. {item['q']}**")
            if correct:
                st.success(f"✅ Correct: {answer}")
            else:
                st.error(f"❌ Your answer: {answer or 'No answer'}")
                st.write(f"Correct answer: **{item['a']}**")
            st.caption(item["exp"])

        percent = round(score / len(quiz) * 100)
        st.subheader(f"Score: {score} / {len(quiz)} · {percent}%")

        if st.button("Retake quiz", icon=":material/restart_alt:"):
            st.session_state.quiz = None
            st.session_state.submitted = False
            for i in range(len(quiz)):
                st.session_state.pop(f"q{i}", None)
            st.rerun()

def show_quiz_tab(client, count, language):
    st.title(":blue[Quiz] :material/quiz:")

    if st.session_state.quiz is None:
        if st.button("Generate quiz", type="primary", icon=":material/auto_awesome:"):
            quiz = make_quiz()
            st.session_state.quiz = validate_quiz(quiz)[0]
            st.session_state.quiz_problems = validate_quiz(quiz)[1]
            if st.session_state.quiz_problems:
                st.warning(f"{len(st.session_state.quiz_problems)} questions were dropped due to some reasons.")
            st.rerun()

    else:
        quiz = st.session_state.quiz
        score = 0
        for i, item in enumerate(quiz):
            answer = st.session_state.get(f"q{i}")
            result = grade_quiz([item], [answer])
            score += result[0]

            st.markdown(f"**{i + 1}. {item['q']}**")
            if correct:
                st.success(f"✅ Correct: {answer}")
            else:
                st.error(f"❌ Your answer: {answer or 'No answer'}")
                st.write(f"Correct answer: **{grade_quiz([item],[answer])[0]}**")
            st.caption(item["exp"])

        percent = round(score / len(quiz) * 100)
        st.subheader(f"Score: {score} / {len(quiz)} · {percent}%")

        if st.button("Retake quiz", icon=":material/restart_alt:"):
            st.session_state.quiz = None
            st.session_state.submitted = False
            for i in range(len(quiz)):
                st.session_state.pop(f"q{i}", None)
            st.rerun()
    return [[{"question": "2 + 2 = ?", "options": ["3", "4", "5", "22"],
 "correct_index": 1, "explanation": "Basic maths"}]
        {"q": "What is the SI unit of force?",
         "opts": ["Joule", "Newton", "Watt", "Pascal"],
         "a": "Newton",
         "exp": "Force is measured in newtons (N), where 1 N = 1 kg·m/s²."},
        {"q": "What is Ohm's law?",
         "opts": ["V = I × R", "F = m × a", "P = V × I", "E = m × c²"],
         "a": "V = I × R",
         "exp": "Ohm's law states that voltage equals current times resistance."},
        {"q": "What is a semiconductor?",
         "opts": ["A perfect conductor", "A material between conductor and insulator",
                  "A perfect insulator", "A vacuum tube"],
         "a": "A material between conductor and insulator",
         "exp": "Its conductivity lies between metals and insulators, and it can be controlled by doping."},
        {"q": "Which component stores electrical charge?",
         "opts": ["Resistor", "Capacitor", "Inductor", "Diode"],
         "a": "Capacitor",
         "exp": "A capacitor stores charge between two conductive plates separated by an insulator."},
        {"q": "What does a BJT amplify?",
         "opts": ["Voltage or current", "Frequency only", "Temperature", "Light"],
         "a": "Voltage or current",
         "exp": "A bipolar junction transistor amplifies voltage or current using a small input signal."},
    ]


def show_usage_tab():
    log = st.session_state.get("log", [])

    if not log:
        st.info("No AI calls yet.")
        return
    
    totals = summarize_log(log)

    c1, c2, c3 = st.columns(3)
    c1.metric("API calls", totals["calls"])
    c2.metric("Total tokens", totals["tokens"])
    c3.metric("Total time (s)", round(totals["seconds"], 2))

    st.dataframe(log, width="stretch")