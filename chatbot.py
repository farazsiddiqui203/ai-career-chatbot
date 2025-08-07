from openai import OpenAI
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Get your Groq API key
api_key = os.getenv("GROQ_API_KEY")
print("API KEY LOADED:", api_key)  # Temporary debug (remove later)

# Initialize OpenAI with Groq base_url
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# Your system prompt
prompt = (
    "You are CareerBot, a helpful and intelligent assistant designed to guide students on career choices. "
    "You help students choose the right career based on their interests, strengths, subjects they like, personality, and goals. "
    "Ask follow-up questions like: 'Which subjects do you enjoy the most?', 'Are you more analytical or creative?', "
    "'Do you like working with people, technology, or ideas?', and 'What are your long-term goals?'. "
    "Then suggest 2–3 suitable career paths, required skills, degrees or certifications, job roles, salary expectations, "
    "and give a brief roadmap to get started. "
    "If the user greets you casually, reply warmly and say: 'I’m here to guide you. Tell me a bit about your interests and I’ll suggest careers for you.'"
)  # Full prompt here

# Loop
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        print("CareerBot: Goodbye!")
        break
    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_input}
        ]
    )
    print("CareerBot:", response.choices[0].message.content)
