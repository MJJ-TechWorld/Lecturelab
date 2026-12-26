import streamlit as st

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

def show_input_screen(client,level, lanuguage):
    if client is None:
        return "API key missing. Add GEMINI_API_KEY to your .env file."
    if client is None:
        return "That doesn't look like a YouTube video link."
    


def show_flashcards_tab(client, count, language):
    pass

def show_quiz_tab(client, count, language):
    pass

def show_uasage_tab():
    pass
