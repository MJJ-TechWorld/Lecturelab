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
    for key in list(st.session_state.keys()):
        if key.startswith("q_"):
            del st.session_state[key]
    st.rerun()

def show_input_screen(client,level, language):

    link = st.text_input("Paste YouTube link here")
    left, center, right = st.columns([1, 1, 1])
    with center:
        if st.button("Build Study Kit", type="primary", icon="🛠️", width="stretch", help="Paste a public YouTube link. Processing can take a minute."):
            if client is None:
                st.error("API key missing. Add GEMINI_API_KEY to your .env file.")
                return
            ID = youtube_id(link)
            if ID is None:
                st.error("That doesn't look like a YouTube video link.")
                return
            st.session_state.link = f"https://www.youtube.com/watch?v={ID}"

            try:
                with st.spinner("Watching the lecture..."):
                    result = extract_notes(client, st.session_state.link, level, language, st.session_state.log)
                    st.session_state.notes = result
            except Exception as e:
                st.session_state.link = None
                st.error(friendly_error(e))
                return

            st.rerun()

def show_flashcards_tab(client, count, language):
    if st.session_state.cards is None:
        if st.button("Generate flashcards", type="primary", icon=":material/school:", width="stretch"):
            try:
                with st.spinner("Generating flashcards..."):
                    cards = make_flashcards(client, st.session_state.notes, count, language,
                                            st.session_state.log)
            except Exception as e:
                st.error(friendly_error(e))
                return
            if not cards:
                st.error("Gemini returned no flashcards. Please try again.")
                return
            st.session_state.cards = cards
            st.session_state.card_pos = 0
            st.session_state.flipped = False
            st.rerun()

    if "card_pos" not in st.session_state:
        st.session_state.card_pos = 0
    if "flipped" not in st.session_state:
        st.session_state.flipped = False

    if st.session_state.cards is None:
        return
    total = len(st.session_state.cards)
    card = st.session_state.cards[st.session_state.card_pos % total]
    if st.session_state.flipped:
        label = "ANSWER"
    else:
        label = "QUESTION"

    st.title(":blue[Flashcards]")
    position = st.session_state.card_pos % total
    st.caption(f"Card {position + 1} of {total} . {label}")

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

def show_quiz_tab(client, count, language):
    
    st.title(":blue[Quiz] :material/quiz:")

    if st.session_state.quiz is None:
        if st.button("Generate quiz", type="primary", icon=":material/auto_awesome:"):
            raw = None
            quiz, problems = None, []
            with st.spinner("Generating quiz, please wait..."):
                try:
                    raw = make_quiz(client, st.session_state.notes, count, language, st.session_state.log)
                    quiz, problems = validate_quiz(raw)
                except Exception as e:
                    st.error(friendly_error(e))
                # qn_list = len(raw)
                # qn_list = list(range(1, qn_list + 1))

            if not quiz:
                st.error("None of the generated questions were usable. Please generate the quiz again.")
                return
            st.session_state.quiz = quiz
            st.session_state.quiz_problems = problems
            st.rerun()

    else:
        quiz = st.session_state.quiz
        # qn_list = list(range(1, len(st.session_state.quiz) + 1))
    
        if not st.session_state.quiz_submitted:
            if st.session_state.quiz_problems:
                st.warning(f"{len(st.session_state.quiz_problems)} questions were dropped due to some reasons.")
                for problem in st.session_state.quiz_problems:
                    st.write(problem)
                    # qn_list.remove(int(problem.split(":")[0].strip()[1:].strip()))
            with st.form("quiz_form"):
                for i,item in enumerate(quiz):
                    st.markdown(f"**{i + 1}. {item['question']}**")
                    st.radio(f"Answer for question {i + 1}", item["options"], index=None, key=f"q_{i}",label_visibility="collapsed")
                if st.form_submit_button("Submit answers", type="primary", icon=":material/check:"):
                    st.session_state.quiz_submitted = True
                    st.rerun()

        else:
            questions = quiz
            answers = []
            for i, item in enumerate(quiz):
                key = f"q_{i}"
                answers.append(st.session_state.get(key))

            results = grade_quiz(questions,answers)
            
            total = len(quiz)

            # for qn,q,result in zip(qn_list,quiz,results[1]):
            for (qn,q) ,result in zip(enumerate(quiz, start=1),results[1]):
                if result["chosen"] is None:
                    st.warning(f"Q{qn}: No answer provided.")
                    st.write(f"Correct answer: **{result['correct']}**")
                    st.caption(f"Explanation: {q['explanation']}")
                elif result["is_correct"]:
                    st.success(f"Q{qn}:✅ Correct. Answer: {result['correct']}")
                else:
                    st.error(f"Q{qn}:❌ Wrong. You chose {result['chosen']}.")
                    st.write(f"Correct answer: **{result['correct']}**")
                    st.caption(f"Explanation: {q['explanation']}")

            score = results[0]
            percent = round(score / total * 100)
            st.metric("Score", f"{score} / {total}", f"{percent}%", delta_color="off")

    if st.button("Retake quiz", icon=":material/restart_alt:"):
        st.session_state.quiz_submitted = False
        for i in range(total):
            st.session_state.pop(f"q_{i}", None)
        st.rerun()
#=======================================================================================

def show_usage_tab():
    log = st.session_state.get("log", [])

    if not log:
        st.info("No AI calls yet.")
        return
    
    calls, tokens, seconds = summarize_log(log)

    c1, c2, c3 = st.columns(3)
    c1.metric("API calls", calls)
    c2.metric("Total tokens", tokens)
    c3.metric("Total time (s)", round(seconds, 2))

    st.dataframe(log, width="stretch")

#----------------------------------------------------------
st.set_page_config(
    page_title="LectureLab",
    page_icon="🎓",
    layout="wide"
)

st.html("""
<style>
/* Dark tech background: navy base, purple and cyan glows, faint circuit grid */
.stApp {
    background-color: #070b1f;
    background-image:
        radial-gradient(circle at 12% 18%, rgba(168, 85, 247, 0.38), transparent 40%),
        radial-gradient(circle at 88% 82%, rgba(34, 211, 238, 0.30), transparent 45%),
        linear-gradient(rgba(96, 165, 250, 0.07) 1px, transparent 1px),
        linear-gradient(90deg, rgba(96, 165, 250, 0.07) 1px, transparent 1px);
    background-size: auto, auto, 40px 40px, 40px 40px;
}
/* Transparent top bar so the background shows through */
header[data-testid="stHeader"] {
    background: transparent;
}
/* Dark sidebar, so its text stays readable */
section[data-testid="stSidebar"] {
    background: rgba(7, 11, 31, 0.92);
}
/* Light text on the dark background, whichever theme the user picks */
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1, .stApp h2,
.stApp h3, .stApp h4, .stApp span {
    color: #e2e8f0;
}
/* Alerts keep dark text, because their backgrounds are light */
div[data-testid="stAlert"] * {
    color: #111827 !important;
}
/* Cards get a dark glass look with a purple border */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(168, 85, 247, 0.35);
    border-radius: 12px;
}
</style>
""")

init_state()
client = get_client()

st.title(" :violet[Welcome to] :red[Lecture]:green[Lab] 🎓")
st.markdown("---")

st.write(":orange[LectureLab transforms any YouTube lecture into a vivid, interactive study kit, complete with chapter-by-chapter insights, luminous flashcards, and a self-grading quiz that makes learning unforgettable. It's an exquisitely intelligent tutor that turns hours of passive viewing into lasting, actionable mastery.]")

st.sidebar.title("Settings")
language = st.sidebar.selectbox("Select Language", LANGUAGES)
level = st.sidebar.selectbox("Select Level", LEVELS)
flashcard_count = st.sidebar.slider("Flashcards", min_value=5, max_value=20, value= 10)
quiz_count = st.sidebar.slider("Quiz questions",min_value=3, max_value=15, value=5)
if st.sidebar.button("New video", type="primary", icon="▶️", width="stretch"):
    reset_state()

st.space()
st.space()

if st.session_state.notes is None:
    show_input_screen(client, level, language)
else:
    left,right = st.columns([1,1])
    with left:
        st.video(st.session_state.link)
    with right:
        st.header(st.session_state.notes["title"])
        st.write(st.session_state.notes["summary"])

    flash_tab, quiz_tab, usage_tab = st.tabs(["Flashcards", "Quiz", "Usage"])
    
    with flash_tab:
        show_flashcards_tab(client, flashcard_count, language)
    with quiz_tab:
        show_quiz_tab(client, quiz_count, language)
    with usage_tab:
        show_usage_tab()