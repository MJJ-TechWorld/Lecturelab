# 🎓 LectureLab

**Missed a lecture? Paste the YouTube link and study from it.**

LectureLab watches a YouTube lecture with Gemini and turns it into a study kit: a summary with timestamped chapters, flashcards, and a quiz that grades itself.

🌐 **Live app:** https://lecturelab-mjj.streamlit.app

---

## ✨ What you get

- 📝 **Notes:** a title, a short summary, timestamped chapters with key points, and key terms
- 🃏 **Flashcards:** made from the notes, so the video is not sent again
- ✅ **Quiz:** Gemini writes the questions and the answer key, and Python grades your answers
- 📊 **Usage panel:** every AI call with its tokens and time taken
- 🌍 **Languages:** English, Hindi or Hinglish
- 🎯 **Levels:** Beginner, Intermediate or Advanced

---

## 🔄 How it works

1. **🎬 Paste a link.** Any public YouTube lecture works.
2. **🧠 Gemini watches the video once.** It reads the pictures, the sound and any slides or code on screen, then returns the notes as structured data.
3. **🃏 Flashcards come from the notes.** The video is not sent again.
4. **🧪 The quiz is checked by Python.** Gemini writes the questions, and the app compares your answers to the answer key.

> [!NOTE]
> Only public videos work. Private and unlisted videos can't be read.

---

## 🗂️ Project structure

```
lecturelab/
├── app.py              # Streamlit screens and tabs
├── gemini_client.py    # every call to Gemini
├── helpers.py          # plain Python logic, no AI
├── config.py           # settings, prompts and schemas
├── requirements.txt    # streamlit, google-genai, python-dotenv
├── .env                # GEMINI_API_KEY (never uploaded)
└── .gitignore          # keeps .env out of Git
```

---

## ⚙️ Run it locally

You need **Python 3** and a **Gemini API key** from Google AI Studio.

**1. Install the packages**

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**2. Add your API key**

Create a file named `.env` in the project folder:

```
GEMINI_API_KEY=your-key-here
```

> [!WARNING]
> Never commit `.env` or paste your key into any code file. `.gitignore` already blocks `.env`.

**3. Start the app**

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## ☁️ Deploy on Streamlit Community Cloud

1. Push the project to a public GitHub repository.
2. Open [share.streamlit.io](https://share.streamlit.io) and create a new app from that repository, with `app.py` as the main file.
3. In the app's **Settings → Secrets**, add:

```
GEMINI_API_KEY = "your-key-here"
```

4. Deploy the app.

---

## 📖 Using the app

1. Paste a YouTube link and click **Build Study Kit**.
2. Pick a language and level in the sidebar.
3. Use the tabs:
   - **Flashcards:** flip each card and move to the next one.
   - **Quiz:** answer the questions and submit to see your score.
   - **Usage:** check how many AI calls were made and what they cost.
4. Click **New video** to start again.

---

## 👨‍💻 Author

**MJJ-TechWorld**

⭐ If you find this project useful, consider giving it a star!

---

## 🛠️ Built with

**Streamlit** · **Google Gen AI SDK (google-genai)** · **python-dotenv** · **Python 3**

---

