import os
import httpx
import trafilatura
from dotenv import load_dotenv
from typing import List, Dict
from duckduckgo_search import DDGS
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=0
)

def fetch_web_content(url: str) -> str:
    try:
        downloaded = trafilatura.fetch_url(url)
        if downloaded:
            result = trafilatura.extract(downloaded)
            return result if result else ""
        return ""
    except Exception:
        return ""

def search_provider_factory(query: str, engine: str = "serper") -> List[Dict]:
    results_data = []
    
    if engine.lower() == "serper":
        api_key = os.getenv("SERPER_API_KEY")
        url = "https://google.serper.dev/search"
        headers = {'X-API-KEY': api_key, 'Content-Type': 'application/json'}
        payload = {"q": query, "num": 3}
        
        try:
            with httpx.Client() as client:
                response = client.post(url, headers=headers, json=payload)
                results = response.json()
                for item in results.get("organic", []):
                    results_data.append({
                        "title": item.get("title"),
                        "link": item.get("link")
                    })
        except Exception: pass

    elif engine.lower() == "duckduckgo":
        try:
            with DDGS() as ddgs:
                for item in list(ddgs.text(query, max_results=3)):
                    results_data.append({
                        "title": item.get("title"),
                        "link": item.get("href")
                    })
        except Exception: pass
            
    return results_data

def execute_search_and_process(query: str, engine: str = "serper") -> List[Dict]:
    raw_results = search_provider_factory(query, engine)
    processed_data = []

    for item in raw_results:
        link = item.get("link")
        content = fetch_web_content(link)
        
        chunks = text_splitter.split_text(content) if content else []
        final_content = chunks[0] if chunks else "No content available."

        processed_data.append({
            "title": item.get("title"),
            "link": link,
            "full_content": final_content
        })
            
    return processed_data

def execute_search_and_process_batch(queries: List , engine: str = "serper") -> str:

    aggregated_context = []
    for q in queries:
        results = execute_search_and_process(q, engine=engine)
        for res in results:
            aggregated_context.append(f"- **Source**: {res['link']}\n  **Content**: {res['full_content']}")
    
    return "\n\n".join(aggregated_context) if aggregated_context else "No online content found."

