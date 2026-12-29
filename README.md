# studybuddy-14days
IDC - 14 Days of AI Agent - Phase 1 - practice/answer submission repo

# StudyBuddy V0.1 📚

A beginner-friendly AI-powered study assistant built using **Python, Streamlit, and LangChain**.

StudyBuddy helps learners understand topics, have conversations with an LLM, and revise concepts using flashcards. The first version includes three modes: Chat, Explain, and Flashcards.

---

## 🚀 Features

### 1. Chat Mode 💬

Have a conversation with the LLM and ask questions about different topics.

**How it works:**
- Users can interact with the LLM through a chat interface.
- Conversation history is maintained using Streamlit's `st.session_state`.
- User messages and LLM responses are appended to `st.session_state.messages`.
- The LLM responds using a friendly, beginner-oriented persona with clear explanations.
- Previous messages are passed along to maintain conversational context.

**Screenshot:**

![StudyBuddy Chat Mode](screenshots/chat_ss.png)

---

### 2. Explain Mode 📖

Get explanations tailored to your learning level.

**How it works:**
- Enter a topic you want to understand.
- Specify the target audience or learning level.
- The LLM generates an explanation based on the given inputs.
- Along with the explanation, it generates a summary of the content.

**Technical implementation:**
- Built using LangChain Expression Language (LCEL).
- Used `RunnablePassthrough.assign()` to preserve the original input while adding intermediate chain outputs.
- Tracked intermediate responses and passed the generated explanation to the next step to create a summary.

**Screenshot:**
change in persona,way of deliverying the sentence according to the input given
![StudyBuddy Explain Mode](screenshots/explain_mode_1.png)
![StudyBuddy Explain Mode](screenshots/explain_mode_2.png)

---

### 3. Flashcard Mode 📝

Turn any topic into flashcards for quick revision.

**How it works:**
- Enter a topic.
- The LLM generates 10 flashcards containing questions and answers.
- Each flashcard can be expanded to reveal its content.
- Streamlit's `st.expander` is used to display the question and answer interactively.

**Screenshot:**

![StudyBuddy Flashcard Mode](screenshots/flashcard_mode.png)

**Input Validation & Error Handling**

The topic input is expected to be a short topic title or keyword, rather than a complete sentence.

If the user enters a sentence instead of a topic title, the application handles the invalid input and displays an error message.

This validation helps ensure that the LLM receives the expected input format before generating flashcards.

Screenshots:
![StudyBuddy Flashcard Mode](screenshots/flashcard_mode_error.png)


---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| LangChain | LLM integration and chain orchestration |
| LCEL | Connecting multiple processing steps |
| RunnablePassthrough | Preserving and passing data between chain steps |
| LLM | Generating conversations, explanations, summaries, and flashcards |

---

## 🧩 Challenges Faced & Learnings

Building the first version came with a few debugging challenges:

**1. Connecting the chat interface with the LLM**

- Faced difficulties integrating the Streamlit chat window with the LLM response.
- Learned how to use `st.session_state` to maintain conversation history across Streamlit reruns.
- Understood how previous messages are passed to the LLM to maintain context.

**2. Runnable object errors**

- Encountered errors while connecting and invoking LangChain Runnable objects.
- Learned that each step in an LCEL pipeline must receive and return compatible inputs and outputs.

**3. Understanding dictionary and list inputs**

- Initially faced confusion when passing a list to a chain that expected a dictionary.
- Learned to inspect the expected input structure of each Runnable and pass data in the required format.

These debugging experiences helped me understand how Streamlit state management and LangChain chains work together.

---

## 📌 What's Next?

StudyBuddy V1 is the starting point. There is more to explore and improve as I continue learning about LLM applications and AI agents.

---

## 👩‍💻 About the Project

Built as part of my hands-on journey into Generative AI and AI agent development.

The goal is not just to build an application, but to understand what happens behind the scenes — how prompts, LLMs, chains, and application state work together.

## 💻 How to Run Locally

Follow these steps to run StudyBuddy V1 on your local machine.

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd studybuddy-14days
```

### 2. Create and activate a virtual environment (optional but recommended)

```bash
python -m venv myenv
```

**Windows (PowerShell):**

```powershell
.\myenv\Scripts\Activate
```

### 3. Install dependencies

Install all required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add the required LLM provider API key.

```env
GROQ_API_KEY=your_api_key_here
```

Keep your API key private. Do not upload your `.env` file to GitHub.

### 5. Run the Streamlit application

```bash
streamlit run app.py
```

### 6. Open StudyBuddy

Once the application starts, Streamlit will provide a local URL in the terminal.

Open the URL in your browser:

```text
http://localhost:8501
```

You can now explore **StudyBuddy V0.1**!