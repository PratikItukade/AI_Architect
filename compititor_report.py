import os
import pandas as pd
from dotenv import load_dotenv
from langchain_groq import ChatGroq # High-speed provider
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()

# --- THE EYES (Live Search) ---
search_tool = TavilySearchResults(max_results=3)

# --- THE HANDS (File Saver) ---
@tool
def save_price_report(data_string: str):
    """Saves price data into a professional CSV report. 
    Format: 'Product,Store,Price' per line."""
    try:
        lines = [line.strip().split(',') for line in data_string.strip().split('\n') if ',' in line]
        df = pd.DataFrame(lines, columns=['Product', 'Store', 'Price'])
        df.to_csv('competitor_prices.csv', index=False)
        return "✅ Achievement Unlocked: Report saved to competitor_prices.csv"
    except Exception as e:
        return f"❌ Logic Error: {e}"

tools = [search_tool, save_price_report]

# --- THE HIGH-SPEED BRAIN ---
# Using Groq avoids the Gemini free-tier bottleneck
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

system_message = (
    "You are a Competitive Intelligence Agent. "
    "1. Search for current prices of the requested product. "
    "2. Compare them. "
    "3. Save the findings to a CSV using save_price_report."
)

agent_executor = create_react_agent(llm, tools)

def run_mission():
    print("⚡ Switching to High-Speed LPU Infrastructure...")
    query = "Find the price of PS5 Pro at Amazon and BestBuy. Save the results."
    
    result = agent_executor.invoke({"messages": [("human", query)]})
    print("\n🤖 Agent Final Report:")
    print(result["messages"][-1].content)

if __name__ == "__main__":
    run_mission()