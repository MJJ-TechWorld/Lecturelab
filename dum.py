# url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=30s"

# markers = ["watch?v=", "youtu.be/", "/shorts/"]

# def s():
#     for marker in markers:
#             if marker in url:
#                 return url.split(marker)[-1].split("?")[0].split("&")[0]
# a = s()
# print(a)#🎓

# def friendly_error(error):
#     Error = str(error).lower()
#     error1 = ["429","quota","resource_exhausted"]
#     error2 = ["private","unlisted","permission","not found","400"]

#     found = any(word in Error for word in error1)
#     if found:
#         message = "Too many requests. Wait a minute and try again."
#     else:
#         found = any(word in Error for word in error2)

#         if found:
#             message = "Couldn't read this video. Make sure it's a public YouTube video."
#         else:
#             message = f"Something went wrong: {error}"

#     return message

import streamlit as st
from config import *


st.set_page_config(
    page_title="lecturelab",
    page_icon="🎓",
    layout="wide"
)


st.title(" :violet[Welcome to] :red[Lecture]:green[Lab] 🎓")
st.markdown("---")

st.write(":orange[LectureLab transforms any YouTube lecture into a vivid, interactive study kit, complete with chapter-by-chapter insights, luminous flashcards, and a self-grading quiz that makes learning unforgettable. It's an exquisitely intelligent tutor that turns hours of passive viewing into lasting, actionable mastery.]")

st.sidebar.title("Settings")
st.sidebar.selectbox("Select Language",LANGUAGES)
st.sidebar.selectbox("Select Level", LEVELS)
st.sidebar.slider("Flashcards", min_value=5, max_value=20, value= 10)
st.sidebar.slider("Quiz questions",min_value=3, max_value=15, value=5)

st.space()
st.space()
left, center, right = st.columns([1, 1, 1])
with center:
    if st.button("Run video", type="primary", icon="▶️", use_container_width=True, help="Paste a public YouTube link. Processing can take a minute."):
        reset_state()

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


st.set_page_config(
    page_title="lecturelab",
    page_icon="🎓",
    layout="wide")

st.set_page_config(page_title="Colored Title", layout="centered")

st.title(" :violet[Welcome to] :red[Lecture]:green[Lab] 🎓")
st.markdown("---")

st.write(":orange[LectureLab transforms any YouTube lecture into a vivid, interactive study kit, complete with chapter-by-chapter insights, luminous flashcards, and a self-grading quiz that makes learning unforgettable. It's an exquisitely intelligent tutor that turns hours of passive viewing into lasting, actionable mastery.]")

st.sidebar.title("Settings")
st.sidebar.selectbox("Select Language",["Hindi","English","Hinglish"])
st.sidebar.selectbox("Select Level", ["Beginner", "Intermediate", "Advanced"])
st.sidebar.slider("Flashcards", min_value=5, max_value=20, value= 10)
st.sidebar.slider("Quiz questions",min_value=3, max_value=15, value=5)
if st.sidebar.button("New video", type="primary", icon="▶️"):
    st.rerun()
st.space()
st.space()
st.text_input("Paste YouTube link here")
left, center, right = st.columns([1, 1, 1])
with center:
    if st.button("Build Study Kit", type="primary", icon="▶️", use_container_width=True, help="Paste a public YouTube link. Processing can take a minute."):
        st.rerun()





# st.subheader("Sub-section")
# st.caption("Small grey text under a heading")

# # Step 3: Colored text with st.markdown (no HTML needed)
# st.markdown(":blue[Blue text] :green[green text] :red[red text] :orange[orange text]")
# st.markdown(":blue-background[Highlighted background] :violet-background[violet highlight]")

# # Step 4: Alert boxes act as colored panels
# st.success("Success panel (green background)")
# st.info("Info panel (blue background)")
# st.warning("Warning panel (yellow background)")
# st.error("Error panel (red background)")

# # Step 5: Colored containers using st.container and st.badge
# with st.container(border=True):
#     st.subheader("A bordered container")
#     st.write("Containers group content and can have a border.")

# st.badge("New", color="blue")
# st.badge("Stable", color="green")
