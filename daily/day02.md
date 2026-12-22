# Day 1 – AI & LLM Fundamentals

## 1. AI Fundamentals

- **AI (Artificial Intelligence):** Technology that enables machines to perform tasks that normally require human intelligence.
- **ML (Machine Learning):** A subset of AI where machines learn patterns from data.
- **Deep Learning (DL):** A subset of ML that uses multi-layered neural networks.
- **GenAI (Generative AI):** AI that creates new content such as text, images, audio, and code.

**Relationship:** AI → ML → Deep Learning → GenAI (GenAI is an area of AI, not strictly the next level in a hierarchy).

## 2. LLM – Large Language Model

- An LLM is an AI model trained on large amounts of text to understand and generate language.
- Examples: GPT, Llama, Gemini, Claude.
- Most modern LLMs use the Transformer architecture.
- LLMs generate responses by predicting the next token based on context.

## 3. Important LLM Terms

| Term | Simple meaning |
|---|---|
| Token | A piece of text processed by a model |
| Tokenizer | Converts text into tokens |
| Embedding | Represents tokens as numerical vectors |
| Context Window | Maximum tokens a model can process in a request |
| Parameters | Values learned during model training |
| Inference | Using a trained model to generate an answer |
| Fine-tuning | Further training an existing model for a specific task |
| Hallucination | A confident but incorrect or unsupported answer |

## 4. How Does an LLM Work?

1. User enters a prompt.
2. Tokenizer converts text into tokens.
3. Tokens are converted into numerical representations.
4. Transformer processes the context using attention mechanisms.
5. Model predicts the next token.
6. This repeats until the response is generated.

**Key terms:** Tokenization, Embeddings, Transformer, Attention, Next-token prediction.

## 5. What Is Hallucination?

Hallucination happens when an LLM generates information that sounds correct but is false or unsupported.

**Why does it happen?**
- Missing or incomplete information.
- Ambiguous questions.
- Outdated knowledge.
- The model predicts likely text rather than independently verifying every fact.

**How to reduce it?**
- Provide relevant context.
- Use reliable sources and RAG.
- Verify important answers.
- Ask the model to state uncertainty.

## 6. What Is an AI Agent?

An AI agent is a system that uses an AI model to work toward a goal by deciding actions, using tools, and checking results.

| Concept | Meaning |
|---|---|
| Chatbot | Mainly responds to user messages |
| AI Agent | Can plan and perform tasks |
| Tool | Performs a specific operation |
| Skill | Reusable instructions for a task |
| Workflow | Predefined sequence of steps |

**Example:**
- Chatbot: Explains why a file validation failed.
- AI Agent: Reads the logs, identifies the error, runs an authorized check, and reports the result.

## 7. Llama vs Ollama

- **Llama:** A family of language models developed by Meta.
- **Ollama:** Software that helps run supported LLMs locally.

Example commands:

```bash
ollama run llama3.2
ollama list
ollama pull llama3.2
```

## 8. Training vs Fine-tuning vs Inference

- **Training:** Teaching a model patterns using data.
- **Fine-tuning:** Adapting an existing model for a particular task.
- **Inference:** Using the trained model to generate outputs.

## 9. RAG – Retrieval-Augmented Generation

RAG connects an LLM to external information.

**How it works:**
1. User asks a question.
2. System searches relevant documents.
3. Relevant information is retrieved.
4. Retrieved information is provided to the LLM.
5. LLM generates an answer using that context.

**Why RAG?** Helps answer questions using current, private, or domain-specific information without retraining the model.

## 10. Interview Questions

**Q1. What is the difference between AI, ML, and DL?**  
AI is the broader field, ML learns from data, and DL uses multi-layered neural networks.

**Q2. What is an LLM?**  
A large language model trained to understand and generate language.

**Q3. What is a token?**  
A small unit of text processed by an LLM.

**Q4. What is a context window?**  
The maximum amount of token information a model can process in a request.

**Q5. Why do LLMs hallucinate?**  
Because they generate likely text and may lack reliable information or verification.

**Q6. What is the difference between a chatbot and an AI agent?**  
A chatbot mainly responds; an agent can plan actions and use tools to achieve a goal.

**Q7. What is fine-tuning?**  
Further training a pretrained model for a specific task or behaviour.

**Q8. What is RAG?**  
A technique that retrieves external information and supplies it to an LLM before generating an answer.

**Q9. What is inference?**  
The process of using a trained model to generate predictions or responses.

**Q10. What is Ollama?**  
A tool for running supported LLMs locally.

## 11. Important Keywords to Remember

AI, ML, Deep Learning, GenAI, LLM, Transformer, Tokenizer, Tokens, Embeddings, Context Window, Parameters, Inference, Fine-tuning, Hallucination, RAG, AI Agent, Skills, Tools, Workflow, Llama, Ollama.

## 12. Learning Resources

1. [Google – Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/)
2. [Hugging Face – LLM Course](https://huggingface.co/learn/llm-course)
3. [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
4. [Ollama Documentation](https://docs.ollama.com/)
5. [Hugging Face – Agents Course](https://huggingface.co/learn/agents-course)

**Today's goal:** Understand the basic AI terminology, how an LLM generates responses, and how an AI agent differs from a chatbot.