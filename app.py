import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()

# --- THE TOOLS ---
search_tool = TavilySearchResults(max_results=3)

@tool
def save_price_report(data_string: str):
    """Saves price data into a CSV. Format: 'Product,Store,Price' per line."""
    lines = [line.strip().split(',') for line in data_string.strip().split('\n') if ',' in line]
    df = pd.DataFrame(lines, columns=['Product', 'Store', 'Price'])
    df.to_csv('client_report.csv', index=False)
    return "✅ Report generated successfully."

tools = [search_tool, save_price_report]
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
agent_executor = create_react_agent(llm, tools)

# --- THE UI (Streamlit) ---
st.set_page_config(page_title="AI Price Architect", page_icon="💰")
st.title("💰 AI Competitor Intelligence Agent")
st.write("Enter a product to generate a real-time price comparison report.")

product_query = st.text_input("What product are we auditing today?", placeholder="e.g. Sony PS5 Pro")

if st.button("Generate Audit"):
    with st.spinner("Agent 1: Researching the live web..."):
        # Existing Researcher Logic
        prompt = f"Find the current OUTRIGHT purchase price of {product_query} at Amazon, BestBuy, and Walmart. Ignore 'starting at' or 'trade-in' prices. If a price seems impossibly low (under $100 for a phone), re-verify or mark as 'Check Manual'.Then save it to a report."
        research_result = agent_executor.invoke({"messages": [("human", prompt)]})
        research_output = research_result["messages"][-1].content
        
        st.subheader("📍 Phase 1: Market Data")
        st.write(research_output)

    with st.spinner("Agent 2: Developing Market Strategy..."):
        # NEW: Strategist Logic (No tools needed, just high-level reasoning)
        strategist_prompt = f"""
        Act as a Senior Retail Strategist. Below is raw price data for {product_query}:
        {research_output}
        
        Provide a 3-bullet 'Action Plan' for a competitor trying to beat these prices. 
        Focus on:
        1. Price Positioning (Premium vs. Budget)
        2. Bundle Opportunities
        3. Predicted Market Trend
        """
        
        # We use the same Groq LLM for speed
        strategy_response = llm.invoke(strategist_prompt)
        
        st.subheader("🧠 Phase 2: Executive Strategy")
        st.info(strategy_response.content)

        # Provide the download button
        if os.path.exists('client_report.csv'):
            with open('client_report.csv', 'rb') as f:
                st.download_button('Download CSV Report', f, file_name='competitor_audit.csv')