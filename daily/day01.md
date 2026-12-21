# Understanding AI, LLMs, Generative AI and GPT Models

A learning guide from AI fundamentals to LLM internals, training, hallucinations, reasoning effort, RAG, and AI agents.

## 1. The AI ecosystem

Artificial Intelligence (AI) is the broad field of building systems that perform tasks associated with human intelligence.

| Concept | Meaning | Example |
|---|---|---|
| AI | Machines performing tasks that require intelligence | ChatGPT, self-driving cars |
| Machine Learning (ML) | Systems learning patterns from data | Spam detection |
| Deep Learning (DL) | ML using multi-layer neural networks | Image recognition |
| Generative AI | AI that generates new content | Text, images, audio |
| LLM | A model trained to understand and generate language | GPT, Llama |
| AI Agent | An AI system that can plan and perform tasks using tools | An agent that reads emails and schedules meetings |

A simplified conceptual hierarchy is:

```text
Artificial Intelligence (AI)
└── Machine Learning (ML)
    └── Deep Learning
        └── Generative AI
            └── Large Language Models (LLMs)
```

This is simplified: Generative AI also includes image, audio and video generation, not just LLMs.

## 2. What is an LLM?

LLM stands for **Large Language Model**.

It is an AI model trained on large amounts of text and other data to learn language patterns, relationships, concepts and structures.

Examples include:

- **GPT** — OpenAI
- **Llama** — Meta
- **Gemini** — Google
- **Claude** — Anthropic
- **DeepSeek** — DeepSeek

### How does an LLM work?

Suppose you enter:

> Python is a programming...

The model predicts what token is likely to come next. Possible predictions might include `language`, `tool`, or `framework`.

It calculates probabilities for possible next tokens and selects one based on its generation settings. It repeats this process until the response is complete.

An LLM is not simply searching a database for an answer. It generates responses using patterns learned during training and information available in its current context.

## 3. How are LLMs trained?

There are several major stages in developing an LLM.

1. **Data collection:** Collect large amounts of text, code, documents and other suitable training data.
2. **Data preprocessing:** Clean, filter, deduplicate and prepare the data.
3. **Tokenization:** Convert text into smaller units called tokens.
4. **Pretraining:** Train the model to predict the next token repeatedly. This teaches language patterns and many other relationships.
5. **Supervised fine-tuning (SFT):** Train the model using examples of desirable questions and answers.
6. **Preference alignment:** Improve responses using human or AI feedback and optimization techniques.
7. **Evaluation and safety testing:** Test accuracy, reasoning, coding, reliability and safety.
8. **Deployment:** Make the trained model available through products or APIs.

### What happens during pretraining?

For example, training data contains:

> India is a country in...

The model learns to predict the next token, perhaps `Asia`.

Initially, predictions are poor. The training process adjusts billions of numerical values called **parameters** to reduce prediction errors.

Training commonly involves:

- Neural networks
- Transformer architecture
- Forward propagation
- Loss calculation
- Backpropagation
- Gradient descent and other optimization methods

### What are parameters?

Parameters are learned numerical values inside a model. They influence how information is processed and how predictions are generated.

A model with billions of parameters has billions of learned numerical values. More parameters do not automatically mean a better model. Data quality, architecture, training methods and post-training also matter.

## 4. What is Llama? Is it different from GPT?

GPT and Llama are both large language model families.

| Feature | GPT | Llama |
|---|---|---|
| Developer | OpenAI | Meta |
| Model type | LLM | LLM |
| Architecture | Transformer-based | Transformer-based |
| Access | Hosted models and APIs | Open-weight releases |
| Customization | Depends on product/API | Can offer more deployment and customization flexibility |

Llama models are generally released with weights that developers can download, subject to their license terms.

GPT models are generally accessed through OpenAI products and APIs rather than downloadable model weights.

**Remember:** GPT and Llama are model families, not separate categories of AI.

## 5. What is a token?

A token is the unit of text that an LLM processes.

A token can represent:

- A complete word
- Part of a word
- A character
- Punctuation
- A combination of characters

For example:

> Artificial Intelligence is interesting.

A tokenizer might split this into several tokens. The exact split depends on the tokenizer.

An approximate English-language estimate is:

- 1 token ≈ 0.75 words
- 100 tokens ≈ 75 words
- 1,000 tokens ≈ 750 words

This is not exact, especially for code and languages other than English.

## 6. What is a context window?

The context window is the maximum amount of token information a model can process in a request.

Imagine a conversation:

1. Explain Python.
2. Explain functions.
3. Explain decorators.
4. Give me a project using all three.

The model uses the available conversation context to understand what you are referring to.

Suppose a hypothetical model has a 100,000-token context window:

| Usage | Tokens |
|---|---:|
| Your prompt | 10,000 |
| Previous conversation | 30,000 |
| Supporting documents | 20,000 |
| Available space for reasoning/output | 40,000 |
| **Total** | **100,000** |

This is an illustrative example, not a real model specification.

Important distinctions:

- **Context window:** How much information can fit in the request.
- **Memory:** Information that can be retained and potentially reused across conversations.
- **Training data:** Information used to develop the model.

These are three different things.

## 7. Why do LLMs hallucinate?

**Hallucination** means an AI model generates information that sounds convincing but is incorrect, fabricated or unsupported.

Example:

Question: "Who invented Python?"

Correct answer: Guido van Rossum.

A hallucinated answer might be: "Python was invented by James Anderson in 1995."

It sounds confident, but it is incorrect.

### Why does hallucination happen?

| Reason | Explanation |
|---|---|
| Prediction-based generation | The model generates likely continuations, not guaranteed facts. |
| Missing knowledge | It may not have reliable information about a topic. |
| Ambiguous prompts | It may interpret your question incorrectly. |
| Outdated information | Its learned knowledge may not reflect recent changes. |
| Weak context | It may lack the documents or details required. |
| Reasoning errors | It may make incorrect assumptions or calculations. |

### How can we reduce hallucinations?

1. Give clear instructions.
2. Provide reliable reference documents.
3. Use web search for current information.
4. Ask the model to distinguish facts from assumptions.
5. Verify important answers independently.
6. Use RAG when answers need to be grounded in a specific knowledge base.

Increasing reasoning effort does not guarantee zero hallucinations.

## 8. What is RAG?

RAG stands for **Retrieval-Augmented Generation**.

It is a technique that allows an LLM to retrieve relevant information from external documents or databases before generating an answer.

For example, imagine you have 500 company policy documents.

Instead of training an LLM again with all 500 documents:

1. Upload documents into a knowledge base.
2. Convert document sections into embeddings.
3. Store embeddings in a vector database.
4. A user asks a question.
5. Retrieve relevant document sections.
6. Send those sections to the LLM.
7. The LLM generates an answer using the retrieved information.

**Real-world example:** An HR chatbot that answers questions using company Workday documentation and payroll policies.

RAG can reduce hallucinations by grounding answers in relevant information, although it cannot eliminate them.

## 9. What is an AI Agent?

An AI Agent is a system that uses an AI model to understand a goal, decide what actions to take, use available tools and work towards completing the task.

A basic chatbot generally responds to your question. An agent can take actions to complete a task.

Example request:

> Find all failed payroll validation records and prepare a report.

A basic LLM might explain how to find failed records.

An AI agent could:

1. Connect to the relevant data source.
2. Retrieve validation logs.
3. Identify failed records.
4. Analyse failure reasons.
5. Generate an Excel report.
6. Return the report.

### Components of an AI Agent

| Component | Purpose |
|---|---|
| LLM | Brain or decision-making model |
| Instructions | Defines its role and boundaries |
| Tools | APIs, Python, databases, browsers |
| Memory/state | Maintains relevant information |
| Planning | Breaks tasks into steps |
| Execution | Performs actions |
| Feedback | Checks results and decides what to do next |

**Important:** An LLM is the model. An agent is the system built around a model.

An agent does not necessarily need an LLM, but modern AI agents commonly use one.

## 10. What is an AI Skill?

A skill is a reusable package of instructions, knowledge and sometimes scripts or resources that helps an AI perform a particular type of task consistently.

Think of an employee:

- Employee = AI model
- Job role = Agent
- Standard operating procedure (SOP) = Skill
- Software applications = Tools

Example: An `Excel Data Validation` skill might contain:

- How to read Excel files.
- How to compare two columns.
- How to identify mismatches.
- How to generate a validation report.
- Rules for handling missing values.

An AI agent can use this skill whenever it needs to perform Excel validation.

| Term | Simple meaning |
|---|---|
| LLM | Generates and understands information |
| Prompt | Instructions given to the model |
| Skill | Reusable knowledge and workflow |
| Tool | Something the AI can use |
| Agent | System that decides and performs tasks |

Skills and tools are not the same. A skill explains how to perform a task; a tool provides the capability to perform an operation.

## 11. How are GPT version names decided?

For example: `GPT-6`

| Part | Meaning |
|---|---|
| GPT | Generative Pre-trained Transformer |
| 6 | Model generation/family identifier |

Historically, OpenAI has used names such as GPT-2, GPT-3, GPT-4 and GPT-5.

There is no universal rule that every model version must be a simple numerical upgrade.

Different model releases can have different:

- Architectures and configurations
- Training datasets
- Training methods
- Reasoning capabilities
- Multimodal capabilities
- Context windows
- Speed and cost characteristics

The exact internal naming decisions and training configurations are not necessarily publicly disclosed.

## 12. What changes from one GPT model to another?

Imagine two GPT models, Model A and Model B. Both receive the same question:

> Write a Python program to identify duplicate records in a 10-million-row dataset.

Their responses and performance may differ because of differences in:

| Factor | What can change? |
|---|---|
| Training | Different training data and methods |
| Parameters | Different learned model configurations |
| Reasoning | Ability to solve complex problems |
| Context window | Amount of information processed |
| Coding | Code generation and debugging performance |
| Multimodal | Understanding images, audio or video |
| Speed | Time taken to generate an answer |
| Cost | Computational resources required |
| Tool use | Ability to interact with external systems |

A newer model is not necessarily better at every task. One might be faster and cheaper, while another might be better at complex reasoning.

## 13. What is reasoning effort in GPT?

Reasoning effort controls how much computational work a reasoning model allocates to solving a task before producing its answer.

Consider two questions.

**Question A:**

> What is the capital of India?

This is straightforward and does not require extensive reasoning.

**Question B:**

> Analyse this Python pipeline, identify why the transformation is failing, trace the data flow, and suggest a corrected implementation.

This requires multiple steps:

- Understand the code.
- Trace dependencies.
- Inspect possible errors.
- Compare alternative explanations.
- Develop a solution.

More reasoning effort can help with Question B.

### Different reasoning levels

| Effort | General behaviour | Suitable tasks |
|---|---|---|
| Low | Less reasoning work | Simple questions, extraction |
| Medium | Balanced reasoning | Coding, analysis, planning |
| High | More extensive reasoning | Debugging, complex problems |
| Extra high | Greater reasoning budget where supported | Difficult multi-step problems |

The exact options depend on the model and product.

### What happens when effort increases?

- **Lower effort:** Usually faster, with lower reasoning-token usage.
- **Medium effort:** Balances response quality, latency and token usage.
- **Higher effort:** Can improve planning and complex problem-solving, but takes more time and tokens.

Reasoning tokens are different from visible answer tokens. They consume part of the model's available context and output budget.

**Does high effort make a smaller model equivalent to a larger model?**

No. Reasoning effort changes how much work a particular model performs. It does not replace the model's underlying capabilities, training or architecture.

## 14. How does ChatGPT decide which model to use?

There are two different concepts:

1. **Model selection:** Which underlying model is running?
2. **Reasoning effort:** How much work should that model spend on the task?

For example:

| Situation | What matters most |
|---|---|
| Simple definition | Speed |
| Excel formula | Accuracy and basic reasoning |
| Python debugging | Coding capability and reasoning |
| Understanding an entire codebase | Context capacity and reasoning |
| Building an AI agent | Planning, reasoning and tool usage |
| Analysing large documents | Context window and document handling |

## 15. How everything connects: A real-world example

Imagine building an AI-powered payroll validation assistant.

```text
User request
    |
    v
AI Agent
    |
    +-------------------+
    |                   |
    v                   v
   LLM                Skills
    |              Payroll validation
    |                   rules
    +---------+---------+
              |
       +------+------+
       |             |
       v             v
     Tools           RAG
  Python, SQL     Payroll docs
       |             |
       +------+------+
              |
              v
        Final output
              |
     - Matched records
     - Failed records
     - Error analysis
     - Validation report
```

This is how the concepts come together in an actual AI application.

## 16. Learning roadmap

Learn these concepts in the following order. Do not jump directly into building agents without understanding LLM fundamentals.

| Stage | Topics | What you should understand |
|---|---|---|
| 1 | AI, ML, DL | Differences and relationships |
| 2 | Neural networks | Neurons, layers, weights, parameters |
| 3 | NLP | How computers process language |
| 4 | Transformers | Attention, encoder, decoder |
| 5 | LLMs | GPT, Llama, token prediction |
| 6 | LLM internals | Tokenization, context, embeddings |
| 7 | Training | Pretraining, fine-tuning, alignment |
| 8 | Limitations | Hallucination, bias, context limitations |
| 9 | GenAI | Text, image, audio generation |
| 10 | RAG | Embeddings, vector databases, retrieval |
| 11 | AI Agents | Planning, tools, memory, execution |
| 12 | Agent skills | Reusable instructions and workflows |

## 17. Learning resources

1. **Hugging Face — Agents Course**  
   LLMs, transformers and AI agents.  
   https://huggingface.co/learn/agents-course

2. **3Blue1Brown**  
   Visual understanding of neural networks and transformers.  
   https://www.3blue1brown.com/

3. **OpenAI Documentation**  
   Models, reasoning, tokens and API concepts.  
   https://developers.openai.com/api/docs/

4. **DeepLearning.AI**  
   Practical GenAI and machine learning courses.  
   https://www.deeplearning.ai/

## 18. Test your understanding

Try answering these five questions to check your understanding.

### Question 1: Which statement correctly describes an LLM?

- A. A database containing answers
- B. A model trained to understand and generate language
- C. A programming language
- D. An operating system

**Answer:** B. An LLM learns language patterns from training data and generates outputs.

### Question 2: What is a token?

- A. A unit of text processed by a model
- B. A complete document
- C. A model parameter
- D. A database table

**Answer:** A. Tokens can be words, word pieces, characters or punctuation.

### Question 3: Why does an LLM hallucinate?

- A. It always searches the internet
- B. It only uses SQL
- C. It can generate plausible but unsupported information
- D. Its context window is unlimited

**Answer:** C. LLMs generate predictions, which can sometimes be factually incorrect.

### Question 4: What is the main difference between an LLM and an AI agent?

- A. They are identical
- B. An agent can use tools and perform actions toward a goal
- C. An LLM always has internet access
- D. An agent cannot use an LLM

**Answer:** B. The LLM is the model; an agent is a system that can use a model and tools to accomplish tasks.

### Question 5: What does reasoning effort control?

- A. The number of training documents
- B. The model's name
- C. The computational effort allocated to reasoning
- D. The number of parameters

**Answer:** C. Reasoning effort changes the amount of reasoning computation, not the model's underlying parameters.

---

## Recommended starting point

Start with:

**How does an LLM work internally?**

Understand these concepts before moving to AI agents:

1. Tokenization
2. Embeddings
3. Neural networks
4. Transformer architecture
5. Attention mechanism
6. Next-token prediction
7. Model training

Once these concepts are clear, RAG and agent development will make much more sense.
