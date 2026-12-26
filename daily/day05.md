A Pydantic class is a Python class used to define the structure of data and automatically validate that data.

1. Normal class: Defines how we create our own Python objects.
2. Pydantic class: Defines the structure of data and provides automatic validation.
3. BaseModel: The parent class that provides Pydantic's validation and data-handling functionality.

# Day 5 – Structured Output: Flashcards and Quizzes

## 1. Structured Output
Structured output converts LLM responses into a predefined format (JSON, objects, etc.) instead of unstructured text.

**Why?** Makes LLM responses predictable and easier for applications to process.

## 2. Pydantic
Pydantic is a Python data validation library that uses type hints to define and validate data structures.

**Important components:**
- `BaseModel` – Base class for defining data models.
- `Field()` – Defines field descriptions, metadata and constraints.
- Type hints – Specify expected data types.
- `ValidationError` – Raised when data fails validation.

**Example:**
```python
class Student(BaseModel):
    name: str
    age: int
```

## 3. Pydantic Model / Schema
A schema defines the expected fields, data types and constraints of a data object.

```python
class Flashcard(BaseModel):
    question: str
    answer: str

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]
```

- `Flashcard` – Represents one flashcard.
- `FlashcardSet` – Represents a collection of flashcards.
- `list[Flashcard]` – A list containing Flashcard objects.

**Nested models:** Using one Pydantic model as a field inside another model.

## 4. `with_structured_output()`
A LangChain method that configures an LLM to generate responses matching a specified schema.

```python
structured_llm = llm.with_structured_output(FlashcardSet)
result = structured_llm.invoke("Generate flashcards about LLMs")
```

**How it works:**
1. Define the schema using Pydantic.
2. Pass the schema to `with_structured_output()`.
3. LangChain communicates the schema to the model.
4. The model generates structured data.
5. LangChain parses and validates the response.
6. Returns a Pydantic object.

## 5. Structured Output vs Data Validation

- **Schema validation:** Checks whether fields, types and constraints match the defined schema.
- **Business validation:** Checks whether values satisfy application-specific rules.
- **Factual validation:** Checks whether generated information is factually correct.

**Important:** Structurally valid output does not guarantee factual accuracy.

## 6. Zero-Based Indexing
Zero-based indexing means list positions start from `0` instead of `1`.

Example:

```python
options = ["Lion", "Tiger", "Elephant", "Zebra"]
```

| Index | Option |
|---|---|
| 0 | Lion |
| 1 | Tiger |
| 2 | Elephant |
| 3 | Zebra |

**Pydantic constraint example:**
```python
answer_index: int = Field(ge=0, le=3)
```

- `ge` – Greater than or equal to.
- `le` – Less than or equal to.

## 7. Applications of Structured Output

| Application | Usage |
|---|---|
| Information extraction | Extract structured fields from text. |
| Classification | Assign predefined categories to input. |
| Quiz generation | Generate questions and answer options. |
| Flashcard generation | Generate question-answer pairs. |
| Data processing | Convert unstructured text into structured records. |
| AI applications | Integrate predictable LLM responses into software. |

## 8. Key Takeaways

- Pydantic defines and validates data structures.
- `BaseModel` creates reusable data models.
- `Field()` adds descriptions and constraints.
- `with_structured_output()` connects LLM generation with a defined schema.
- Nested models represent complex data structures.
- Schema validation checks structure, not factual correctness.
- Structured output makes LLM applications more predictable and easier to integrate.

### One-line Summary
**Pydantic defines the schema, LangChain connects it to the LLM, and structured output provides data in a predictable, validated format.**