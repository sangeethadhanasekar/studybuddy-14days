# reads key-value pairs from a .env file into os.environ -> Python access config and secrets via os.getenv()
from  langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv,dotenv_values
from langchain_groq import ChatGroq
import os

load_dotenv()

def get_llm():
    provider = os.getenv("LLM_PROVIDER","groq").lower()
    if provider == "groq":
        model = os.getenv("GROQ_MODEL","openai/gpt-oss-120b")
        temperature = float(os.getenv("GROQ_TEMPERATURE",0.5))
        return ChatGroq(model=model, temperature=temperature)
    elif provider == "google":
        model = os.getenv("GOOGLE_MODEL","gemini-flash-lite-latest")
        temperature = float(os.getenv("GOOGLE_TEMPERATURE",0.5))
        return ChatGoogleGenerativeAI(model=model, temperature=temperature)

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")
# # Pick a current model from console.groq.com/docs/models
# llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)
# # temp =0 -> determinstic tem=1-> creative
# reply = llm.invoke(
# [
#     ("system","You are a patient teacher for absolute beginners."),
#     ("user", "Explain about LLM in three lines")
# ]

# )

# print(f"\npatient teacher reply {reply.content}")


# reply = llm.invoke(
# [
#     ("system","You are a strict examiner"),
#     ("user", "Explain about LLM in three lines")
# ]

# )
# print(f"\nstrict examiner reply {reply.content}")

# reply = llm.invoke(
# [
#     ("system","You are a friendly peer who explain things with cricket examples"),
#     ("user", "Explain about LLM in three lines")
# ]

# )
# print(f"\nFriendly assistance reply: {reply.content}")


