import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# Load prompt templates
def load_template(path):
    with open(path, "r") as f:
        return f.read()

# Query Ollama API
def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except Exception as e:
        return f"Error contacting Ollama: {e}"

# Load templates
zero_template = load_template("prompts/zero_shot_template.txt")
one_template = load_template("prompts/one_shot_template.txt")

# 20 E-commerce queries
queries = [
"How do I track my order?",
"My discount code is not working.",
"Can I cancel my order after placing it?",
"How long does shipping take?",
"Do you ship internationally?",
"I received a damaged product. What should I do?",
"How do I return an item?",
"When will my refund be processed?",
"Can I change my delivery address?",
"My payment was deducted but order not confirmed.",
"Do you offer cash on delivery?",
"How can I contact customer support?",
"Can I exchange a product for a different size?",
"What payment methods do you accept?",
"Is there a warranty on electronics?",
"How do I apply a coupon code?",
"Why is my order delayed?",
"Can I preorder an item?",
"Do you restock sold-out products?",
"How do I update my account information?"
]

# Create results file
os.makedirs("eval", exist_ok=True)

with open("eval/results.md", "w", encoding="utf-8") as f:

    f.write("| Query # | Customer Query | Prompting Method | Response | Relevance | Coherence | Helpfulness |\n")
    f.write("|--------|---------------|----------------|----------|-----------|-----------|-------------|\n")

    for i, query in enumerate(queries, 1):

        print(f"\nProcessing Query {i}...")

        # Zero-shot
        zero_prompt = zero_template.replace("{query}", query)
        zero_response = query_ollama(zero_prompt)

        f.write(f"| {i} | {query} | Zero-Shot | {zero_response} | | | |\n")

        # One-shot
        one_prompt = one_template.replace("{query}", query)
        one_response = query_ollama(one_prompt)

        f.write(f"| {i} | {query} | One-Shot | {one_response} | | | |\n")

print("\nFinished! Results saved in eval/results.md")