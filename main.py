
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: Groq API key not found!")
    exit()

# Connect to Groq
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# Choose article input method
print("\n===== AI TEXT SUMMARIZER =====")
print("1. Read article from input.txt")
print("2. Enter article manually")

choice = input("\nChoose an option (1 or 2): ").strip()

if choice == "1":
    try:
        with open("input.txt", "r", encoding="utf-8") as file:
            article = file.read()
    except FileNotFoundError:
        print("Error: input.txt was not found!")
        exit()

elif choice == "2":
    print("\nPaste or type your article below.")
    print("Enter END on a new line when finished:\n")

    lines = []

    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    article = "\n".join(lines)

else:
    print("Invalid option! Please choose 1 or 2.")
    exit()

# Validate article
if not article.strip():
    print("Error: Article cannot be empty!")
    exit()

# System prompt
system_prompt = """
You are an expert text summarizer.
Summarize articles clearly and accurately.
Do not add information that is not present in the article.
Always provide exactly three key takeaways.
"""

# User prompt
user_prompt = f"""
Summarize the following article in 4-5 sentences.

After the summary, provide exactly three key takeaways
as bullet points.

Article:
{article}
"""

try:
    print("\nGenerating summary...")

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        max_tokens=500,
        temperature=0.3
    )

    result = response.choices[0].message.content

    # Display summary
    print("\n========== ARTICLE SUMMARY ==========\n")
    print(result)

    # Save output
    with open("output.txt", "w", encoding="utf-8") as file:
        file.write(result)

    print("\n=====================================")
    print("Summary successfully saved to output.txt!")

except Exception as error:
    print("\nAn error occurred while communicating with the AI:")
    print(error)
