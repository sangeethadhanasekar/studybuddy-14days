# # explain_chain()

# # study_chain()
# from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate,HumanMessagePromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from llm import get_llm

# llm = get_llm()

# # .format_messages() immediately converts templates into a static list of messages (list[BaseMessage]), rather than returning a Runnable template object that LCEL's | pipe can pass variables into later.
# # 1. Use .from_template() to create reusable message templates
# sytem_instruct = SystemMessagePromptTemplate.from_template(
#     "You explain topics to a {level} learner in under 120 words."
# )
# human_ques = HumanMessagePromptTemplate.from_template(
#     "Explain {topic} in beginner friednly way"
# )

# # explain = ChatPromptTemplate.from_messages([
# #     ("system", "You explain topics to a {level} learner in under 120 words."),
# #     ("human", "Explain {topic}."),
# # ])

# # 2. Use .from_messages() to combine them into a Runnable ChatPromptTemplate
# explain = ChatPromptTemplate.from_messages([sytem_instruct ,human_ques])


# explain_chain = explain | llm | StrOutputParser()
# # print(explain_chain.invoke({"level": "school", "topic": "embeddings"}))

# # # Step 2 of the workflow: explanation -> revision points
# points = ChatPromptTemplate.from_template(
#     "Turn this into 3 short revision bullet points:\n\n{text}"
# )
# study_chain = explain_chain | (lambda text: {"text": text}) | points | llm | StrOutputParser()

# topics = [{"level": "college", "topic": t} for t in ["tokens", "temperature", "context window"]]
# for result in study_chain.batch(topics,config={"max_concurrency": 2}):
#     print(result, "\n******************************************")

##############################################################################################################################
# from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate
# from llm import get_llm
# from langchain_core.output_parsers import StrOutputParser
# llm= get_llm()

# chat_prompt = ChatPromptTemplate([
#     ("system","you are trainer who teaches {level} audience"),
#     ("human","Explain {topic} with easy explanations in 200 words")
# ])

# chat_chain = chat_prompt | llm | StrOutputParser()
# # result_chat = chat_chain.invoke({"level":"kindergarden", "topic":"Alphabets"})
# # print(result_chat)

# points = ChatPromptTemplate.from_template("give three  short examples based on the given para:\n\n {text}")
# points_chain = chat_chain | (lambda text: {"text":text}) | points| llm | StrOutputParser()
# # print(points_chain.invoke({"level":"college","topic":"tokens"}))
# topics = [{"level":"school","topic":t} for t in ['fruits','maths','science']]
# print(points_chain.batch(topics))
##############################################################################################################################
from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_core.runnables import RunnablePassthrough
from llm import get_llm
from schemas import *
import groq


import streamlit as st

llm= get_llm()
def study_chain_func(st):
    level = st.sidebar.text_input("Enter the level of audience eg.Fresher,Student,etc.")
    print(level)
    if level:
        for m in st.session_state.messages:
                        st.chat_message(m["role"]).write(m["content"])

        if study_topics := st.chat_input("Enter the topic to be explained."):
        
            st.session_state.messages.append({"role": "user", "content": study_topics})
            st.chat_message("user").write(study_topics)


            system_prompt = SystemMessagePromptTemplate.from_template(
                "You are a learning assistant which explain concepts provided to you in friendly way to {level} audience"
            )

            human_prompt = HumanMessagePromptTemplate.from_template(
                "Explain {topic} with short 3 real world example "
            )

            explain_prompt = ChatPromptTemplate.from_messages([system_prompt,human_prompt])

            explain_chain = explain_prompt | llm | StrOutputParser()

            study_prompt = ChatPromptTemplate.from_template(
                "Povide what the content is saying about,where we can use them ,how we need to use them .provide side headings respectively. infer the para given below: \n\n {content}"
            )

            # study_chain = explain_chain | (lambda text: {"explanation":text,"content":text}) | study_prompt | llm | StrOutputParser()
            study_chain = (
                RunnablePassthrough.assign(explanation = explain_chain) |
                RunnablePassthrough.assign(
                    study_result = (
                        (lambda data: {"content": data["explanation"]})|
                        study_prompt | llm | StrOutputParser()
                )
                )
            )
            # study_topics = [{"level":"fresher", "topic":k} for k in ["OS","llm"]]
            
            results = study_chain.invoke({"level":level ,"topic":study_topics, "messages":st.session_state.messages})
            st.chat_message("ai").write("AI Explanation" + results["explanation"])
            st.chat_message("ai").write("summary of AI" + results["study_result"])
            st.session_state.messages.append({"role": "ai", "content": results})
        # for item, result in zip(study_topics, results):

        #         print("\n==============================")
        #         print("Level:", item["level"])
        #         print("Topic:", item["topic"])

        #         print(type(result))
        #         print(result)
        #         print("\n--- Explanation ---")
        #         print(result["explanation"])

        #         print("\n--- Study Result ---")
        #         print(result["study_result"])

def make_quiz(llm,topic:str):
    make_quiz = llm.with_structured_output(QuizSet, method="json_schema")
    result = make_quiz.invoke(topic)
    return result

def play_quiz (llm,topic:str):
    mark = 0
    result = make_quiz(llm,topic)
    print(result)

    total_marks = len(result.questions)

    for  i, item in enumerate(result.questions):
        print(f"\n **** score:{mark}/{total_marks}****\n")
        while True: 
            print(f" question {i + 1}: {item.question}\n{item .option} \n")
            option = input(" provide the answer a/b/c: ").lower().strip()
            if len(option) != 1 or option not in "abc":
                print("\n ---Provide valid option ---\n")
                continue

            if option == item.answer.lower():
                mark+=1
                print(f"Your answer is correct!")
                break
            else:
                print(f"your answer is wrong! correct option is: {item.answer}")
                break
        
        
    result_msg = [print(message) for message in ["You PASSED!" if mark > 3 else "TRY AGAIN! to score more!"]]
            


def make_flashcards(topic:str):
    try:
        if topic:
            card_set = llm.with_structured_output(FlashCardSet)
            if topic.strip():
                result = card_set.invoke(topic)
                for card in result.cards:
                    with st.expander(card.question):
                        st.write(card.answer)
            else:
                raise ValueError("title cannot be blank! Refresh and try again!")
    
    except groq.BadRequestError as e:
        st.error(f"Groq API Request Error: {e.message}")

# make_flashcards(llm,topic="Make 5 flashcard on animals")
# make_quiz(llm,topic="Make quiz on animals topics")
# play_quiz (llm,topic="Make quiz on easy LLM topics")
# study_chain_func(st)