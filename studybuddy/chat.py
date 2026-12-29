from llm import get_llm
from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage,HumanMessage

def chat(history, user):
        history.append(HumanMessage(user))
        result = llm.invoke(history)
        history.append(result)
        history = [history[0]] +history[-10:]
        return result,history

llm = get_llm()
history = [ SystemMessage("You are StudyBuddy, a friendly study helper for beginners.")]

while True:
    user = input ("You: ")
    if user.lower() in ("exit","close"):
        print("exited...")
        break
    result,history_ls = chat(history,user)
    print("StudyBuddy AI: ", result.content)

    print("\n\n history: ", history_ls)
