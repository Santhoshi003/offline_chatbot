\# Setup Instructions



\## 1. Install Ollama



Download and install Ollama from the official website:



https://ollama.com



After installation verify it using:



```

ollama --version

```



Expected output example:



```

ollama version 0.18.0

```



\---



\## 2. Download the Llama 3.2 Model



Run the following command to download the model:



```

ollama pull llama3.2:3b

```



Verify installation:



```

ollama list

```



Expected output:



```

NAME           ID          SIZE

llama3.2:3b    xxxxxxxx    2.0 GB

```



\---



\## 3. Clone the Repository



Clone the project repository and navigate to the folder.



```

git clone <your-repository-url>

cd offline-chatbot-ollama

```



\---



\## 4. Create a Python Virtual Environment



```

python -m venv venv

```



Activate the environment.



Windows (Git Bash):



```

source venv/Scripts/activate

```



\---



\## 5. Install Required Libraries



```

pip install requests datasets

```



\---



\## 6. Run the Chatbot



Run the chatbot script:



```

python chatbot.py

```



The script will send queries to the local Llama model and generate responses.



\---



\## 7. View Evaluation Results



The generated responses are stored in:



```

eval/results.md

```



Open it using:



```

cat eval/results.md

```



The file contains:



\* Customer queries

\* Model responses

\* Manual evaluation scores



