\# AI Text Summarizer



An AI-powered text summarization application developed using Python and the Groq API. It converts lengthy text articles into concise summaries and extracts three important key takeaways.



\## Features



\- Summarizes articles using AI.

\- Generates exactly three key takeaways.

\- Supports reading articles from a `.txt` file.

\- Supports manually entering articles through the terminal.

\- Displays generated summaries in the terminal.

\- Saves generated results to `output.txt`.

\- Uses separate system and user prompts.

\- Handles missing files, empty input, and API errors.



\## Technologies Used



\- Python

\- Groq API

\- OpenAI Python SDK

\- python-dotenv

\- Git and GitHub



\## Project Structure



```text

TXON\_01/

│

├── main.py

├── input.txt

├── output.txt

├── .env.example

├── .gitignore

└── README.md

```



\## Setup Instructions



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd TXON\_01

```



\### 2. Create a virtual environment



```bash

python -m venv .venv

```



Activate it on Windows:



```cmd

.venv\\Scripts\\activate

```



\### 3. Install dependencies



```bash

python -m pip install openai python-dotenv

```



\### 4. Configure the API key



Create a `.env` file in the project directory using `.env.example` as a template.



Add your Groq API key:



```env

GROQ\_API\_KEY=your\_actual\_api\_key

```



Never upload your actual API key to GitHub.



\### 5. Run the application



```bash

python main.py

```



Choose one of the available input methods:



1\. Read an article from `input.txt`.

2\. Enter an article manually in the terminal.



The generated summary and three key takeaways are displayed in the terminal and saved to `output.txt`.



\## How It Works



1\. Python reads the article from a text file or accepts manual input.

2\. The application constructs a system prompt and a user prompt.

3\. The prompts and article are sent to the Groq API using the OpenAI-compatible Python SDK.

4\. The AI model generates a concise summary and three key takeaways.

5\. The generated response is displayed and saved to a text file.



\## AI Model



`openai/gpt-oss-20b` through Groq's API.



\## Internship Project



Developed as part of the TXON AI Engineer Internship — Task 1: Basic Prompting \& Text Summarizer API.

