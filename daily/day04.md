# LangChain – Prompts, Templates, Chains, LCEL and Runnables

## 1. What are Prompts in LangChain?

- A **Prompt** is the instruction or input given to an LLM to guide its response.
- Prompts define the rules, constraints, context, tone, role, and expected output format.
- Example: "You are a patient teacher. Explain concepts using simple words."

## 2. Types of Prompts

### A. PromptTemplate

- `PromptTemplate` is used to create a basic text prompt with dynamic variables.
- Suitable for simple, single-text prompts.

Example:
```python
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    "Explain {topic} in simple words."
)

result = prompt.invoke({"topic": "LLM"})
```

### B. ChatPromptTemplate

- `ChatPromptTemplate` is used to create chat-based prompts containing multiple messages and roles.
- It supports roles such as System, Human, and AI.
- Useful when we need to provide different instructions for different message roles.

Example:
```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a {role}. Explain in {tone} tone."),
    ("human", "{question}")
])

result = prompt.invoke({
    "role": "teacher",
    "tone": "simple",
    "question": "What is an LLM?"
})
```

### PromptTemplate vs ChatPromptTemplate

| PromptTemplate | ChatPromptTemplate |
|---|---|
| Creates a single text prompt | Creates a list of chat messages |
| Suitable for basic text instructions | Suitable for role-based conversations |
| Uses dynamic variables | Uses dynamic variables across messages |
| Usually produces a string | Produces a ChatPromptValue containing messages |

## 3. Message Types in ChatPromptTemplate

LangChain provides different message template classes:

### A. SystemMessagePromptTemplate
- Used to define the system instructions.
- Controls the model's role, behaviour, tone, and constraints.
- Supports dynamic variables for reusable instructions.

### B. HumanMessagePromptTemplate
- Used to define the user's message or question.
- Supports dynamic variables to insert user input.

### C. AIMessagePromptTemplate
- Used to represent an AI message in the prompt.
- Useful for providing example AI responses or representing previous assistant messages.

### D. MessagesPlaceholder
- Used to insert a dynamic list of messages into a chat prompt.
- Commonly used to inject conversation history.

Example:
```python
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])
```

## 4. Important ChatPromptTemplate Methods

### A. from_template()
- Creates a prompt template from a single text string.
- Supports dynamic variables.

```python
prompt = ChatPromptTemplate.from_template(
    "Explain {topic}"
)
```

### B. from_messages()
- Creates a ChatPromptTemplate from multiple messages.
- Each message can have a role and a template.

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a teacher."),
    ("human", "{question}")
])
```

### C. format_messages()
- Replaces dynamic variables with their actual values.
- Returns a list of formatted messages.
- It does not return a plain string.

```python
messages = prompt.format_messages(
    question="What is GenAI?"
)
```

### D. format()
- Formats the prompt by replacing dynamic variables.
- Returns a string representation of the formatted prompt.

### E. invoke()
- Formats the prompt using the provided input dictionary.
- Returns a PromptValue, which can be passed to an LLM.

### F. batch()
.batch() is a Runnable method used to execute a chain for multiple inputs.

**Important:** `ChatPromptTemplate` expects a list of messages when directly constructed. For a single string template, use `ChatPromptTemplate.from_template()`.

## 5. What is a Chain in LangChain?

- A **Chain** connects multiple LangChain components so that one component's output becomes the next component's input.
- It helps create a sequence of operations.

Example:
```python
chain = prompt | llm
```

Here:
- `prompt` creates the formatted prompt.
- `llm` receives the formatted prompt and generates a response.
- `|` connects the components.

The output from the prompt automatically flows into the LLM.

## 6. What is LCEL?

**LCEL = LangChain Expression Language**

- LCEL is a way to build chains using the pipe (`|`) operator.
- It connects LangChain components together.
- Data flows from left to right.
- The output of one step becomes the input of the next step.

Example:
```python
chain = prompt | llm | StrOutputParser()
```

Flow:
1. Prompt formats the input.
2. LLM generates a response.
3. StrOutputParser extracts the response as a string.

## 7. What is a Runnable?

- A **Runnable** is a standard interface used by LangChain components.
- Runnables support methods such as `.invoke()`, `.batch()`, and `.stream()`.
- Prompt templates, chat models, output parsers, and chains can all work as Runnables.

### Important Runnable Methods

| Method | Purpose |
|---|---|
| `.invoke()` | Runs a chain for one input |
| `.batch()` | Runs a chain for multiple inputs |
| `.stream()` | Streams the output as it is generated |
| `.ainvoke()` | Asynchronously runs a chain |
| `.abatch()` | Asynchronously runs multiple inputs |

## 8. What is StrOutputParser?

- `StrOutputParser` converts an LLM response into a plain Python string.
- Chat models generally return an `AIMessage` object containing response content and metadata.
- `StrOutputParser` extracts the text content from the message.
- If the model output is already a string, it passes it through unchanged.

Example:
```python
from langchain_core.output_parsers import StrOutputParser

chain = prompt | llm | StrOutputParser()

response = chain.invoke({
    "question": "What is GenAI?"
})

print(response)
```

### Why use StrOutputParser?

1. **Display:** Easily display the model response to users.
2. **Logging:** Store the response as plain text.
3. **Text processing:** Pass the response to other text-processing functions.
4. **Standardisation:** Get a consistent string output instead of handling AIMessage objects.

## 9. What is .batch()?

- `.batch()` is a Runnable method used to execute a chain for multiple inputs.
- It accepts a list of inputs and returns a list of outputs in the same order.
- It can process multiple requests concurrently, depending on the Runnable implementation.
- Useful when we need to process multiple prompts without manually writing a sequential loop.
- Instead of waiting for one LLM request to finish before starting the next (like a standard for loop with .invoke()), .batch() sends multiple requests simultaneously using a thread pool.


Example:
```python
questions = [
    {"question": "What is AI?"},
    {"question": "What is GenAI?"},
    {"question": "What is an LLM?"}
]

responses = chain.batch(questions)

for response in responses:
    print(response)
```

### .invoke() vs .batch()

| .invoke() | .batch() |
|---|---|
| Processes one input | Processes multiple inputs |
| Returns one output | Returns a list of outputs |
| Useful for individual requests | Useful for bulk processing |
| Usually one call at a time | Can use concurrent execution |

**Note:** `.batch()` may use parallel execution, but exact concurrency depends on the Runnable implementation and configuration. It does not guarantee that every request is sent simultaneously.

## 10. Complete LCEL Flow

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful teacher. Explain in simple words."),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()

response = chain.invoke({
    "question": "What is an LLM?"
})

print(response)
```

### Execution Flow

User Input → ChatPromptTemplate → LLM → StrOutputParser → Final String Response

---

## Quick Revision

| Concept | Simple Definition |
|---|---|
| Prompt | Instructions given to an LLM |
| PromptTemplate | Creates a dynamic text prompt |
| ChatPromptTemplate | Creates a prompt with multiple chat messages |
| System Message | Defines model behaviour and instructions |
| Human Message | Contains the user's question |
| AI Message | Represents an assistant message |
| MessagesPlaceholder | Inserts dynamic conversation messages |
| Chain | Connects multiple components |
| LCEL | Builds chains using the `\|` operator |
| Runnable | Standard interface for executing LangChain components |
| StrOutputParser | Extracts the LLM response as a string |
| `.from_template()` | Creates a prompt from a text template |
| `.from_messages()` | Creates a chat prompt from multiple messages |
| `.format_messages()` | Formats a chat prompt into a list of messages |
| `.invoke()` | Executes a Runnable for one input |
| `.batch()` | Executes a Runnable for multiple inputs |
| `.stream()` | Streams output as it is generated |


## difference between Workflow and Agent
- Workflow: The developer defines the steps in advance. The system follows a predefined sequence.
- Agent: The LLM decides what action to take next based on the user's request and the current situation.

# Workflow vs Agent in GenAI

## 1. What is a Workflow?
- A workflow is a predefined sequence of steps to complete a task.
- The developer decides the steps and execution order.
- It follows the same process unless predefined conditions change the flow.

**When to use:**
- When the task has fixed, predictable steps.
- When you need more control over execution.
- When the same process is repeated.

**Example – Quiz Generator:**
1. User enters a topic.
2. LLM generates 5 questions.
3. System validates the questions.
4. Questions are displayed.

## 2. What is an Agent?
- An agent uses an LLM to decide what action to take next.
- It can choose and use tools depending on the user's request.
- It can change its execution path based on the results.

**When to use:**
- When the next step depends on the user's input.
- When multiple tools or actions are available.
- When the task requires flexible decision-making.

**Example – AI Study Tutor:**
1. User asks about Python loops.
2. Agent decides to explain the concept.
3. Agent gives a practice question.
4. Agent evaluates the user's answer.
5. If the answer is incorrect, it decides to explain again with another example.

## 3. Workflow vs Agent

| Workflow | Agent |
|---|---|
| Predefined steps | LLM decides next action |
| Developer controls execution | LLM has decision-making flexibility |
| More predictable | More adaptive |
| Suitable for fixed tasks | Suitable for dynamic tasks |

## 4. Can We Combine Both?
Yes! A real-world application can use both.

**Example – StudyBuddy:**
- Workflow: User registration → Subject selection → Learning session.
- Agent: Understands the question → Explains → Generates quiz → Evaluates answers.

## Quick Remember

- **Workflow:** Developer decides what happens next.
- **Agent:** LLM decides what happens next.

An agent can also operate within a predefined workflow with boundaries and rules.

Here is a simple explanation you can add to your LangChain learning notes.

````markdown

## RunnablePassthrough.assign() in LangChain

### What is RunnablePassthrough?
- `RunnablePassthrough` is used to pass input data from one step to the next without changing it.
- `.assign()` adds new key-value pairs to an existing input dictionary while preserving its existing keys.

### Difference between Lambda and assign()

| Operation | What happens? |
|---|---|
| `lambda data: {"content": ...}` | Creates a new dictionary; previous keys are lost. |
| `RunnablePassthrough.assign()` | Adds or updates a key; preserves existing keys. |

### Example

```python
study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    |
    RunnablePassthrough.assign(
        study_result=(
            (lambda data: {"content": data["explanation"]})
            | study_prompt
            | llm
            | StrOutputParser()
        )
    )
)
```

### Step-by-Step Execution

**1. Initial Input**

```python
{
    "level": "fresher",
    "topic": "OS"
}
```

**2. First assign()**

```python
RunnablePassthrough.assign(
    explanation=explain_chain
)
```

- Runs `explain_chain` using the original input.
- Adds the generated response under the `explanation` key.
- Preserves the original keys.

Output:

```python
{
    "level": "fresher",
    "topic": "OS",
    "explanation": "Operating System is..."
}
```

**3. Lambda Function**

```python
lambda data: {"content": data["explanation"]}
```

- Receives the complete dictionary from the previous step.
- Extracts only the `explanation` value.
- Creates a new dictionary with the key `content`.
- This is needed because `study_prompt` expects `{content}`.

Output:

```python
{
    "content": "Operating System is..."
}
```

**4. study_prompt → llm → StrOutputParser()**

- `study_prompt` uses the content to create a detailed prompt.
- `llm` generates the study response.
- `StrOutputParser()` converts the response into a plain string.

**5. Second assign()**

```python
RunnablePassthrough.assign(
    study_result=...
)
```

- Adds the final response under `study_result`.
- Preserves the original input and `explanation` key.

### Final Output

```python
{
    "level": "fresher",
    "topic": "OS",
    "explanation": "Operating System is...",
    "study_result": "Detailed study explanation..."
}
```

### Execution Flow

Input Dictionary  
    ↓  
First assign() → Adds explanation  
    ↓  
Lambda → Maps explanation to content  
    ↓  
study_prompt → Formats the prompt  
    ↓  
LLM → Generates detailed response  
    ↓  
StrOutputParser() → Extracts plain text  
    ↓  
Second assign() → Adds study_result  
    ↓  
Final Dictionary → Contains all original and generated values

### Key Takeaways

- `RunnablePassthrough` passes the input forward.
- `.assign()` adds new keys without removing existing ones.
- `lambda` can transform data into a new dictionary.
- `|` connects Runnable components sequentially.
- The final output retains the original input and the newly assigned results.

````