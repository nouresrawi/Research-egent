import os
from dotenv import load_dotenv
from app.agent import run_research_pipeline

load_dotenv()

def main():
    print("---  Starting Full Multi-Provider Test ---")
    
    query = "Compare the 2025 financial revenue of Apple and Microsoft."
    print("\n---  Scenario 1: LLM=OpenRouter | Search=Serper ---")
    try:
        result1 = run_research_pipeline(query, search_provider="serper")
        print("Serper Test Finished Successfully!")
        print(f"Preview: {result1[:200]}...")
    except Exception as e:
        print(f" Serper Error: {e}")

    print("\n---  Scenario 2: LLM=OpenRouter | Search=DuckDuckGo ---")
    try:
        result2 = run_research_pipeline(query, search_provider="duckduckgo")
        print(" DuckDuckGo Test Finished Successfully!")
        print("---  DuckDuckGo Final Report ---")
        print(result2) 
    except Exception as e:
        print(f"DuckDuckGo Error: {e}")

if __name__ == "__main__":
    main()