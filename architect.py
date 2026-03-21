import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Initialize the Gemini brain
# We use 'gemini-2.5-flash' for speed in development
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

def run_architect():
    print("🤖 Gemini Architect System Online...")
    goal = input("What system should we architect today? (e.g., 'Automated Content Creator'): ")
    
    # We use a simple prompt to trigger the 'Architect' reasoning
    prompt = f"Act as a Senior AI Architect. Create a 3-step technical workflow for an AI Agent that solves: {goal}. List specific tools needed."
    
    try:
        response = llm.invoke(prompt)
        print("\n--- GEMINI ARCHITECT PROPOSAL ---\n")
        print(response.content)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Check if your API key is correct and you have credits.")

if __name__ == "__main__":
    run_architect()