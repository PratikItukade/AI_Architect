import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()

# --- STEP 1: DEFINE THE TOOL ---
@tool
def get_competitor_price(product_name: str, competitor_name: str):
    """Searches for a specific product price on a competitor's website."""
    # In a real scenario, this would be a web scraper. 
    # For now, we are building the 'logic' of the agent.
    database = {
        "iphone 15": {"amazon": "$799", "bestbuy": "$749"},
        "macbook air": {"amazon": "$999", "bestbuy": "$949"}
    }
    price = database.get(product_name.lower(), {}).get(competitor_name.lower(), "Price not found")
    return f"The price for {product_name} at {competitor_name} is {price}."

tools = [get_competitor_price]

# --- STEP 2: INITIALIZE THE BRAIN ---
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# --- STEP 4: ASSEMBLE THE AGENT ---
agent_executor = create_react_agent(llm, tools)

# --- STEP 5: RUN THE TEST ---
print("🚀 Agent is ready to analyze...")
query = "Compare the price of an iPhone 15 between Amazon and BestBuy."
result = agent_executor.invoke({"messages": [{"role": "user", "content": query}]})
print("\n✅ Agent Response:")
if "messages" in result:
    print(result["messages"][-1].content)
else:
    print(result)