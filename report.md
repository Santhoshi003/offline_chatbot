\# Evaluation Report: Offline Customer Support Chatbot



\## Introduction



This project evaluates the feasibility of building a \*\*customer support chatbot that runs completely offline\*\* using the Llama 3.2 (3B) model served through Ollama.



The objective was to test whether a locally deployed language model can effectively answer common \*\*e-commerce customer support queries\*\* while maintaining privacy and eliminating API costs.



Additionally, the project compares two prompt engineering techniques:



• Zero-Shot Prompting

• One-Shot Prompting



\---



\## Methodology



Twenty realistic customer support queries were created by adapting examples from the Ubuntu Dialogue Corpus to an e-commerce context.



Examples include questions related to:



• Order tracking

• Returns and refunds

• Payment methods

• Shipping policies

• Account management



Two prompting strategies were used.



\### Zero-Shot Prompting



The model receives instructions and the customer query without any example responses.



The model must rely only on the instructions to generate the response.



\### One-Shot Prompting



The prompt contains \*\*one example query-response pair\*\* before the actual customer query.

This helps guide the model’s tone and formatting.



\---



\## Evaluation Criteria



Each response was manually evaluated using three metrics.



\*\*Relevance (1–5)\*\*

How well the response answers the customer's question.



\*\*Coherence (1–5)\*\*

Whether the response is grammatically correct and easy to understand.



\*\*Helpfulness (1–5)\*\*

Whether the response provides useful or actionable information.



\---



\## Results



After evaluating all responses, the following trends were observed.



| Prompt Method | Avg Relevance | Avg Coherence | Avg Helpfulness |

| ------------- | ------------- | ------------- | --------------- |

| Zero-Shot     | 4.6           | 5.0           | 4.1             |

| One-Shot      | 4.7           | 5.0           | 4.2             |



\### Observations



• Both prompting techniques produced grammatically correct responses.

• One-Shot prompting slightly improved consistency and helpfulness.

• Zero-Shot responses sometimes asked follow-up questions instead of providing direct answers.



Example:



Customer query: \*"My discount code is not working."\*



Zero-Shot response asked for more details rather than suggesting possible solutions.



One-Shot response followed the structured customer support tone shown in the example prompt.



\---



\## Conclusion



The Llama 3.2 (3B) model is capable of handling many common customer support questions even when running locally.



Advantages of this approach include:



• Complete data privacy

• No dependency on external APIs

• No API usage costs

• Fully offline operation



However, several limitations exist.



\### Limitations



• The model does not have access to real-time order data

• Some responses are vague or generic

• Local inference is slower compared to cloud GPUs



\---



\## Future Improvements



Possible improvements include:



• Integrating the chatbot with a product database

• Adding a retrieval-augmented knowledge base

• Using larger models such as Llama 3.2 8B

• Building a web interface for the chatbot



