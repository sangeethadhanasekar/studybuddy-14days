from pydantic import BaseModel, Field, field_validator
from llm import get_llm

# class Flashcard(BaseModel):
#     question: str = Field(description="A short question")
#     answer: str = Field(description="A one-line answer")

# class FlashcardSet(BaseModel):
#     topic: str
#     cards: list[Flashcard]

# card_maker = get_llm().with_structured_output(FlashcardSet)
# result = card_maker.invoke("Make 5 beginner flashcards about LLM templates.")


# for card in result.cards:
#     print("Q:", card.question)
#     print("A:", card.answer, "\n")

from pydantic import BaseModel,Field
from llm import get_llm

class FlashCard(BaseModel):
    question: str = Field(description= "A short question")
    answer: str = Field(description="A one line answer")

class FlashCardSet(BaseModel):
    topic:str
    cards: list[FlashCard]

# # cardset = llm.with_structured_output(FlashCardSet)
# result = cardset.invoke("Make 3 memorycards on llm topic")
# print(result)
# for card in result.cards:
#     print(f"question: {card.question}\n nswer:{card.answer} \n\n")

class QuizQuestion(BaseModel):
    question: str = Field(description="one line question")
    option: str= Field(description="three option for the question with alphabet numbering, reshuffle the answer options")
    answer: str = Field(description= " one correct option which denotes answer")

    @field_validator("answer")
    @classmethod
    def validate_answer(cls, value, info):
        options = info.data.get("options", [])

        if value.upper() not in ["A", "B", "C"]:
            raise ValueError("Answer must be A, B or C")

        return value.upper()

class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]  = Field(
        min_length=5,
        max_length=5)