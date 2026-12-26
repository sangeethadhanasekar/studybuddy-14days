import time

from dotenv import load_dotenv
from  langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
# from studybuddy.llm import ChatGroq

load_dotenv()
model_catalogue ={
    
    # "google_gemma" : ChatGoogleGenerativeAI(model= "gemma-4-31b-it"),
    "groq_large_model" : ChatGroq(model="openai/gpt-oss-120b", temperature=0.5),
    "groq_small_model" : ChatGroq(model="openai/gpt-oss-20b", temperature=0.5),
    "google_gemini" : ChatGoogleGenerativeAI(model= "gemini-flash-lite-latest",temperature=0.5)
}
for model_name, model in model_catalogue.items():
    print(model_name,"*****************************************")
    start_time = time.time()
    response = model.invoke([
    ("system","You are a strict examiner"),
    ("user", "Explain about LLM in three lines")
])
    elapsed = time.time() - start_time
    print(f"modelname->{model_name}:timetaken->{elapsed}s: response -> {response.content}")
