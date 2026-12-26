# Day 3 – LLM Internals, Model Formats & Frameworks

## 1. LLM Fundamentals

### What are Parameters and Weights?

- **Parameters:** Learnable numerical values in a model.
- **Weights:** The learned numerical values that determine how information is processed by the model.
- During training, the model adjusts its weights to learn patterns from data.

**Remember:** Parameters are the learnable values; weights are the learned values after training.

### Important Model Terms

| Term | Meaning |
|---|---|
| Pre-trained Model | A model already trained on a large dataset |
| Fine-tuning | Further training an existing model for a specific task |
| Inference | Using a trained model to generate predictions or responses |
| Model Architecture | The structure and design of a model |
| Tokenizer | Converts text into tokens that a model can process |

---

## 2. Model Architecture and Transformers

### What is Model Architecture?

Model architecture defines how a model is structured and how information flows through it.

It describes the model's components and how they work together.

### What is Transformer Architecture?

Transformer is a neural network architecture widely used in modern LLMs.

Important components:

- **Embedding:** Converts token IDs into numerical vectors.
- **Positional Information:** Helps the model understand token positions.
- **Self-Attention:** Helps the model identify relationships between tokens.
- **Feed-Forward Network:** Processes information within each layer.
- **Output Layer:** Produces scores used to predict the next token.

**Key terms:** Tokenization, Embeddings, Positional Encoding, Attention, Q, K, V, Neural Networks.

---

## 3. Model Storage Formats

A trained model contains millions or billions of learned numerical values called weights.

These weights need to be stored in files so that compatible software can load and use them.

### What is SafeTensors?

- SafeTensors is a file format used to store model tensors, including model weights.
- It is designed for safe and efficient loading.
- Commonly used in Hugging Face model repositories.

Example:

`model.safetensors`

### What is GGUF?

- GGUF stands for GPT-Generated Unified Format.
- It is a file format designed to store LLMs and associated metadata.
- Commonly used with inference engines such as llama.cpp and compatible local-running tools.
- Supports different quantization formats.

Example:

`llama-3.2-1b-instruct-q4_k_m.gguf`

#### Understanding a GGUF filename

| Part | Meaning |
|---|---|
| llama-3.2 | Model family/version |
| 1b | Approximately 1 billion parameters |
| instruct | Instruction-tuned model |
| q4 | 4-bit quantization family |
| k_m | Quantization variant |
| .gguf | Model file format |

### SafeTensors vs GGUF

| SafeTensors | GGUF |
|---|---|
| Stores model tensors | Stores model tensors and metadata |
| Common in Hugging Face ecosystem | Common in local inference ecosystem |
| Often used with Transformers | Often used with llama.cpp |
| Commonly stores original or fine-tuned weights | Frequently used for quantized models |

**Remember:**
- `.safetensors` = Model tensor storage format.
- `.gguf` = Model storage and inference-oriented format.
- Neither is a model itself.

---

## 4. What is Quantization?

Quantization reduces the numerical precision used to represent model weights.

For example:

| Format | Precision |
|---|---|
| FP32 | 32-bit floating point |
| FP16 | 16-bit floating point |
| Q8 | Approximately 8-bit quantization |
| Q4 | Approximately 4-bit quantization |

### Why do we need quantization?

A full-precision model can require substantial memory.

Quantization helps to:

- Reduce model file size.
- Reduce memory requirements.
- Make local inference possible on smaller computers.
- Potentially improve inference speed.

**Trade-off:** Lower precision can reduce model quality, depending on the model and quantization method.

---

## 5. What is Hugging Face Transformers?

- Transformers is an open-source Python library developed by Hugging Face.
- It helps developers load, use, train and fine-tune pretrained AI models.
- It supports many model architectures and tasks, including text generation, classification and summarisation.

Example:

```bash
pip install transformers torch
```

Example Python code:

```python
from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="gpt2"
)

result = generator("Artificial Intelligence is")

print(result)
```

**Remember:**
- Transformers = Python library.
- GGUF = Model file format.
- SafeTensors = Model tensor storage format.
- Llama = Model family.

---

## 6. What is KV Cache?

**KV Cache (Key-Value Cache)** is temporary memory that stores previously calculated attention keys and values so the model can reuse them while generating subsequent tokens.

### Why is it needed?

Imagine asking an LLM:

"Explain AI in simple words."

The model generates:

- AI
- is
- a
- technology
- that
- ...

When generating the next token, the model needs information from previous tokens.

**Without KV Cache:**
- Previously calculated attention information may need to be recalculated repeatedly.

**With KV Cache:**
- Previously calculated Key and Value information is stored.
- The model reuses it when generating subsequent tokens.
- This reduces repeated computation and improves generation efficiency.

**Important:** KV Cache is temporary runtime memory, not permanent model storage like GGUF or SafeTensors.

---

## 7. Model Inference

Inference is the process of using a trained model to generate an output.

### Basic inference flow

1. User enters a prompt.
2. Tokenizer converts text into token IDs.
3. Model processes the tokens.
4. Transformer layers calculate attention and other operations.
5. Model predicts the next token.
6. KV Cache helps reuse previous attention calculations.
7. The process repeats until the response is generated.

**Important:** Inference does not normally update the model's learned weights.

---

## 8. Calling an LLM Using Python

We can directly connect to an LLM provider using its Python SDK.

### Without LangChain – Direct Groq API

Install:

```bash
pip install groq
```

Python code:

```python
from groq import Groq

client = Groq(api_key="YOUR_API_KEY")

response = client.chat.completions.create(
    model="YOUR_MODEL_NAME",
    messages=[
        {"role": "user", "content": "Explain AI"}
    ]
)

print(response.choices[0].message.content)
```

### With LangChain – Groq Integration

Install:

```bash
pip install langchain-groq
```

Python code:

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="YOUR_MODEL_NAME",
    temperature=0
)

response = llm.invoke("Explain AI")

print(response.content)
```

### Python vs LangChain

| Python | LangChain |
|---|---|
| Programming language | LLM application framework |
| Write API calls and logic yourself | Provides reusable integrations |
| Build custom workflows | Connect prompts, models, tools and retrievers |
| More manual integration | Simplifies common integrations |

**Remember:**

- Python = Write the application logic.
- Groq = Provides access to hosted models.
- LangChain = Simplifies connecting LLMs with other application components.

LangChain does not contain Groq's models. It provides an integration that communicates with Groq's API.

---

## 9. What is LangGraph?

LangGraph is a Python framework used to build AI agents and workflows involving multiple steps, decisions, loops and persistent state.

It is part of the LangChain ecosystem.

### Why LangGraph?

Imagine building a payroll validation agent.

1. Read input data.
2. Validate the data.
3. Identify errors.
4. Decide whether to retry.
5. Generate a final report.

If validation passes, generate the report.

If validation fails, investigate or retry.

LangGraph helps manage this execution flow.

### Three Important Building Blocks

| Component | Meaning | Example |
|---|---|---|
| State | Information maintained during execution | Input data, validation result |
| Nodes | Individual functions that perform tasks | Validate file, call LLM |
| Edges | Connections deciding the next step | Pass or fail condition |

### Simple LangGraph Flow

```text
START
  |
  v
Read Input
  |
  v
Validate Data
  |
  v
Check Result
  |
  +---- PASS ----> Generate Report
  |
  +---- FAIL ----> Investigate Error
                         |
                         v
                       Retry
  |
  v
END
```

### Important Features

- State management
- Conditional branching
- Loops
- Persistence
- Human-in-the-loop approvals
- Streaming execution

**Remember:**

- Python = Build the logic.
- LangChain = Connect the components.
- LangGraph = Control the workflow.

---

## 10. Evaluating LLM Performance

A model should not be selected based only on how quickly it responds.

We need to evaluate both performance and answer quality.

### A. Performance Metrics

| Metric | What to Check | Good Result |
|---|---|---|
| Average Latency | Average response time | Lower is better |
| Median Latency | Typical response time | Lower is better |
| P95 Latency | Response time below which 95% of requests complete | Lower is better |
| Success Rate | Successful requests vs total requests | Closer to 100% |
| Output Tokens/sec | How quickly the model generates text | Higher is better |
| Cost per 1K Requests | Estimated cost for 1,000 similar requests | Lower is better |

### B. Quality Metrics

Speed does not mean the answer is correct.

Score each model's answers from 1 to 5.

| Metric | What to Evaluate |
|---|---|
| Accuracy | Is the information factually correct? |
| Relevance | Does it answer the actual question? |
| Completeness | Does it cover important points? |
| Clarity | Is the explanation easy to understand? |
| Instruction Following | Did it follow the requested format and length? |

### C. How to Choose the Best Model?

There is no single best model for every use case.

| Requirement | Prioritise |
|---|---|
| Chatbot | Quality + Latency |
| Coding Assistant | Accuracy + Code Correctness |
| Summarisation | Accuracy + Completeness |
| Real-time Application | Latency + Reliability |
| Budget Application | Cost + Quality |
| High-traffic Application | Throughput + Reliability |

**Remember:** Always test models using the same prompts and evaluation dataset before comparing them.

---
## day3 HW
```bash
model_catalogue ={
    
    # "google_gemma" : ChatGoogleGenerativeAI(model= "gemma-4-31b-it"),
    "google_gemini" : ChatGoogleGenerativeAI(model= "gemini-flash-latest"),
    "groq_model" : ChatGroq(model="openai/gpt-oss-120b", temperature=0.3) 
}
for model_name, model in model_catalogue.items():
    print(model_name,"*****************************************")
    start_time = time.time()
    response = model.invoke("What is genai? answer in one line")
    elapsed = time.time() - start_time
    print(f"modelname->{model_name}:timetaken->{elapsed}s: response -> {response.content}")
```
| Model Name | Time Taken | Response |
|---|---:|---|
| Google Gemini | 129.41 seconds (2 min 9 sec) | Generative AI (GenAI) is a type of artificial intelligence capable of creating new content—such as text, images, audio, and code—based on patterns learned from existing data. |
| Groq (GPT-OSS-120B) | 0.66 seconds | GenAI (generative AI) is artificial intelligence that creates new content—like text, images, audio, or code—by learning patterns from existing data. |



# LLM Performance and Response Quality Benchmark

| Model Name | System Prompt | User Prompt | Time Taken (s) | Score (/5) | Observation |
|---|---|---|---:|---:|---|
| **Friendly Peer (Cricket Examples)** | You are a friendly peer who explains things with cricket examples. | Explain about LLM in three lines. | | | |
| Groq Large | Same as above | Same as above | 2.50 | 3.0 | Explained three points with detailed information and aligned with the system prompt. |
| Groq Small | Same as above | Same as above | 1.15 | 3.5 | Short, crisp, and to-the-point explanation in three lines. |
| Google Gemini | Same as above | Same as above | 7.23 | 2.0 | Good explanation, but took longer and did not follow the three-line instruction. |
| **Patient Teacher for Beginners** | You are a patient teacher for absolute beginners. | Explain about LLM in three lines. | | | |
| Groq Large | Same as above | Same as above | 1.17 | 3.5 | Provided a detailed explanation with some advanced terminology. |
| Groq Small | Same as above | Same as above | 0.95 | 3.0 | Explained the concept using simple and easy-to-understand words. |
| Google Gemini | Same as above | Same as above | 1.85 | 3.5 | Provided a good explanation with an example that made the concept easier to understand. |
| **Strict Examiner** | You are a strict examiner. | Explain about LLM in three lines. | | | |
| Groq Large | Same as above | Same as above | 0.91 | 3.5 | Used advanced vocabulary and technical terminology. |
| Groq Small | Same as above | Same as above | 0.92 | 3.0 | Used ordinary, everyday language with a simple explanation. |
| Google Gemini | Same as above | Same as above | 1.81 | 3.0 | Provided a crisp and concise explanation. |

## Overall Benchmark Summary

| Model Name | Average Time (s) | Average Score (/5) |
|---|---:|---:|
| Groq Large (gpt-oss-120b) | 1.53 | 3.33 |
| Groq Small (gpt-oss-20b) | 1.01 | 3.17 |
| Google Gemini (gemini-flash-lite-latest) | 3.63 | 2.83 |

## Key Observations

- **Groq Large:** Achieved the highest average response-quality score.
- **Groq Small:** Delivered the fastest average response time with concise explanations.
- **Google Gemini:** Provided useful explanations and examples but had higher average latency.
