# Offline Customer Support Chatbot using Ollama & Llama 3.2

## Overview

This project implements an offline AI-powered customer support chatbot for an e-commerce platform using Ollama and the Llama 3.2 (3B) model.

The chatbot processes customer queries locally without sending data to external servers, ensuring data privacy and eliminating API costs.

It also compares Zero-Shot and One-Shot prompting techniques.

---

## Objectives

* Build a chatbot that runs completely offline
* Use Llama 3.2 (3B) for response generation
* Apply prompt engineering techniques
* Compare Zero-Shot vs One-Shot prompting
* Evaluate model responses using scoring metrics

---

## Tech Stack

* Python
* Ollama
* Llama 3.2 (3B)
* HuggingFace Datasets
* Requests Library

---

## System Architecture

```
User Query
   ↓
chatbot.py (Python Script)
   ↓
HTTP POST Request
   ↓
Ollama Server (Local)
   ↓
Llama 3.2 Model
   ↓
Generated Response
   ↓
eval/results.md
```

---

## Project Structure

```
offline-chatbot-ollama
│
├── chatbot.py
├── README.md
├── setup.md
├── report.md
│
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval/
    └── results.md
```

---

## How It Works

1. Customer queries are defined in chatbot.py
2. Queries are inserted into prompt templates
3. Requests are sent to the Ollama API
4. The Llama model generates responses
5. Results are stored in eval/results.md
6. Responses are manually evaluated

---

## Prompting Techniques

### Zero-Shot Prompting

The model receives only instructions and the query.

### One-Shot Prompting

The prompt includes one example to guide the response format.

---

## Evaluation Metrics

Responses are evaluated based on:

* Relevance (1–5)
* Coherence (1–5)
* Helpfulness (1–5)

---

## Results Summary

| Method    | Relevance | Coherence | Helpfulness |
| --------- | --------- | --------- | ----------- |
| Zero-Shot | 4.6       | 5.0       | 4.1         |
| One-Shot  | 4.7       | 5.0       | 4.2         |

---

## Key Observations

* One-Shot prompting improves consistency
* Zero-Shot responses sometimes request additional details
* Both methods produce grammatically correct outputs

---

## Advantages

* Runs completely offline
* Ensures data privacy
* No API usage cost
* Simple setup

---

## Limitations

* No access to real-time order data
* Slower than cloud-based models
* Some responses may be generic

---

## Future Improvements

* Integrate with real-time data sources
* Add retrieval-based knowledge system
* Use larger models
* Develop a web interface

---

## Author

Santhoshi
