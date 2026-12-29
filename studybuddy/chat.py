from llm import get_llm
from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage,HumanMessage
llm = get_llm()

#day 6 
def chat(history, user):
    history.append(HumanMessage(user))
    result = llm.invoke(history)
    history.append(result)
    history = [history[0]] +history[-10:]
    return result,history


    history = [ SystemMessage("You are StudyBuddy, a friendly study helper for beginners.")]

    while True:
        user = input ("You: ")
        if user.lower() in ("exit","close"):
            print("exited...")
            break
        result,history_ls = chat(history,user)
        print("StudyBuddy AI: ", result.content)

        print("\n\n history: ", history_ls)

def chat_window_func(st):
    

    if "messages" not in st.session_state:
        st.session_state.messages = []

    SYSTEM = { "role": "system",
                "content": "You are StudyBuddy, a friendly study helper."}

    for m in st.session_state.messages:
        st.chat_message(m["role"]).write(m["content"])

    if prompt := st.chat_input("Ask me anything you are studying"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user").write(prompt)

        reply = llm.invoke( [SYSTEM] + st.session_state.messages).content

        st.chat_message("Studybuddy").write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

