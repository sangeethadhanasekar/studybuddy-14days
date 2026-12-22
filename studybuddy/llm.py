# reads key-value pairs from a .env file into os.environ -> Python access config and secrets via os.getenv()
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Pick a current model from console.groq.com/docs/models
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.3)
# temp =0 -> determinstic tem=1-> creative
reply = llm.invoke(
[
    ("system","You are a patient teacher for absolute beginners."),
    ("user", "Explain about LLM in three lines")
]

)

print(f"\npatient teacher reply {reply.content}")


reply = llm.invoke(
[
    ("system","You are a strict examiner"),
    ("user", "Explain about LLM in three lines")
]

)
print(f"\nstrict examiner reply {reply.content}")

reply = llm.invoke(
[
    ("system","You are a friendly peer who explain things with cricket examples"),
    ("user", "Can you help me to join your cricket team da?")
]

)
print(f"\nFriendly assistance reply: {reply.content}")