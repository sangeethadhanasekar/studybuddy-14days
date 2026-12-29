# Understanding Large Language Models (LLMs)

## 1. What are LLMs?

**Large Language Models (LLMs)** are transformer-based neural networks trained on massive amounts of text data. They learn language patterns and relationships between words to understand and generate human-like text.

### How do LLMs work?

LLMs primarily use two important components:

- **Self-Attention:** Helps the model understand the relationships between different words in a sentence by identifying which words are important in a given context.
- **Feed-Forward Layers:** Process the information received from the attention mechanism and transform it into useful representations.

### Stages of LLM Training

1. **Pre-training:** The model learns general language patterns from large amounts of text data, typically by predicting missing or next tokens.
2. **Fine-tuning:** The pre-trained model is further trained using task-specific or curated datasets to improve its performance for particular tasks.
3. **RLHF (Reinforcement Learning from Human Feedback):** Human feedback is used to improve the model's responses and align its behaviour with human preferences.

### How are LLMs evaluated?

Some commonly used evaluation metrics include:

- **Perplexity:** Measures how well a language model predicts the next token. Lower perplexity generally indicates better predictive performance.
- **BLEU:** Measures the similarity between generated text and reference text, commonly used in machine translation.

### Applications of LLMs

- Chatbots and virtual assistants
- Code generation
- Text summarisation
- Question answering
- Language translation
- Content generation

### Challenges of LLMs

- **Bias:** Models can reflect biases present in their training data.
- **Hallucination:** Models may generate incorrect or fabricated information while presenting it confidently.
- **High Computational Cost:** Training and running large models require significant computing resources.

---

## 2. SystemMessage vs SystemMessagePromptTemplate

Both are used to provide system-level instructions to an LLM in LangChain, but they serve different purposes.

### SystemMessage

`SystemMessage` represents an actual, finalized system message that is sent to the LLM.

- Contains static, ready-to-use text.
- Does not perform variable substitution.
- Can be passed directly to `llm.invoke()`.

### SystemMessagePromptTemplate

`SystemMessagePromptTemplate` acts as a dynamic blueprint for creating a system message.

- Supports dynamic variables using `{variable_name}`.
- Replaces variables with actual values at runtime.
- Useful when system instructions need to change based on the input.
- Calling `.format()` with the required variables produces a `SystemMessage`.

### Key Differences

| Feature | SystemMessage | SystemMessagePromptTemplate |
|---|---|---|
| Purpose | Represents an actual, finalized message. | Acts as a template to generate a system message. |
| Dynamic Variables | No variable substitution. | Supports dynamic variables. |
| Curly Braces | Treats `{variables}` as literal text. | Replaces `{variables}` with actual values. |
| Usage | Passed directly to `llm.invoke()` or used in a prompt structure. | Used when system instructions need customization. |
| Output | Already a message object. | `.format()` produces a `SystemMessage`. |

### Example

**1. Using SystemMessage**

```python
from langchain_core.messages import SystemMessage

system_message = SystemMessage(
    content="You are a helpful Python tutor."
)

response = llm.invoke([system_message])
```

Here, the system instruction is static and does not change between calls.

**2. Using SystemMessagePromptTemplate**

```python
from langchain_core.prompts import SystemMessagePromptTemplate

system_template = SystemMessagePromptTemplate.from_template(
    "You are a helpful {subject} tutor."
)

system_message = system_template.format(subject="Python")

response = llm.invoke([system_message])
```

Here, `{subject}` is a placeholder that gets replaced with `"Python"` when the template is formatted.

### When should you use each?

- Use **SystemMessage** when your system instruction is fixed and does not require dynamic values.
- Use **SystemMessagePromptTemplate** when you want to reuse the same instruction structure with different values.

**Remember:**

`SystemMessage` = Ready-to-use message.

`SystemMessagePromptTemplate` = Reusable template that generates a message dynamically.

## 3. Hands-on: Maintaining Conversation History in StudyBuddy

### Objective
To understand how an LLM can maintain context by passing previous conversation messages along with the current user input.

### Conversation History

```python
history = [
    SystemMessage(
        content='You are StudyBuddy, a friendly study helper for beginners.'
    ),

    HumanMessage(content='hi'),

    AIMessage(
        content='Hey there! 👋 I’m StudyBuddy, your friendly study helper. '
                'How can I assist you today? Whether you need help with a '
                'concept, study tips, or just a quick review, I’ve got you covered!'
    ),

    HumanMessage(content='I am sangi'),

    AIMessage(
        content='Nice to meet you, Sangi! 😊 What can I help you study or learn today?'
    ),

    HumanMessage(content='I live in chennai'),

    AIMessage(
        content='That’s awesome! Chennai’s a vibrant city—so many great spots '
                'to hit the books. What’s on your study agenda right now? '
                'Any particular subject or topic you’d like a hand with?'
    ),

    HumanMessage(content='what is llm in one line'),

    AIMessage(
        content='LLM (Large Language Model) is an AI system trained on massive '
                'text data to generate, understand, and manipulate human language.'
    ),

    HumanMessage(content='full form of AI in one line'),

    AIMessage(
        content='AI stands for **Artificial Intelligence**.'
    )
]
```

### Observations

1. When I introduced myself as Sangi, StudyBuddy remembered my name in the subsequent response.
2. When I mentioned that I live in Chennai, it used that information in its response.
3. I asked multiple questions, and StudyBuddy responded based on the latest input while retaining the previous conversation context.

### Key Learning

- An LLM does not automatically remember previous conversations.
- We need to pass the conversation history (`HumanMessage` and `AIMessage`) along with the current input to maintain context.
- The system message provides the chatbot's role and behaviour.
- The conversation history helps the chatbot generate context-aware responses.

**My takeaway:** A chatbot can maintain conversational memory by receiving the previous conversation history with every new request. The model itself is not permanently remembering the conversation; the application manages and provides that context.