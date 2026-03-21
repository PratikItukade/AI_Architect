import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent

load_dotenv()

# --- STEP 1: INITIALIZE THE LIVE SEARCH TOOL ---
search_tool = TavilySearchResults(max_results=3)
tools = [search_tool]

# --- STEP 2: INITIALIZE THE BRAIN ---
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# --- STEP 3: ASSEMBLE THE AGENT (The 2026 Way) ---
# This uses 'create_react_agent' from the correct package
agent_executor = create_react_agent(llm, tools)

# --- STEP 4: RUN A LIVE TEST ---
def run_live_analysis():
    print("🌐 Agent is connecting to the live internet...")
    user_input = "Find the current price of a Sony PS5 Pro at 3 different retailers and tell me which is cheapest."
    
    # Run the agent and get the result
    result = agent_executor.invoke({"messages": [("human", user_input)]})
    print(result)

if __name__ == "__main__":
    run_live_analysis()