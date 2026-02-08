# Misraj Research Agent
Welcome to **Misraj**, a smart AI Research Assistant that browses the web to find facts, summarize information, and give you professional reports.

## What is this project?
This project is an AI-powered Research Agent. It doesn't just answer questions; it goes to the internet, searches on Google or DuckDuckGo, reads the content of the websites, and then writes a short, accurate answer based only on what it found

###Project Architecture
The project is divided into four main parts to keep the code clean and easy to manage:
    **`ui.py` (The Face): A friendly interface built with Streamlit where you can type your questions.
    **`main.py`(The Bridge): A FastAPI server that receives your requests and sends them to the Agent.
    **`agent.py` (The Brain): This is where the AI logic lives. it plans the search and summarizes the results.
    **`tools.py` (The Hands): The functions that actually go to the internet, search, and scrape text from websites.

## The Agent's Rules
    Context First: It only uses the information it found online. If the answer is not in the context, it says "I don't know".
    Polite & Professional: It refuses to do unethical or non-research tasks.
    The Agent is designed to be "Language Agnostic." It can receive a query in Arabic, generate search queries in Arabic, and process Arabic web content.


##How it works?
When you ask a question, the Agent follows these steps to ensure high Recall and variety:
### 1- Advanced Query Expansion: 
the Agent performs Multi-Query Expansion instead of relying on a single search string.
    The Mechanism: The Agent analyzes the user's intent and generates 3 distinct, targeted search queries.
    Technical Justification (Why?):
    * Maximizing Recall: In Information Retrieval, "Recall" refers to the system's ability to find all relevant documents. A single query might be biased toward a specific source; by using multiple queries, we cover more "Semantic Ground" and reduce the risk of missing critical data.
    *Diversity of Sources:  ensures a diverse dataset from various perspectives, which is essential for a balanced and comprehensive research report
    
### 2- Web Search:
 The Agent does not rely on a static database, it performs Real-time Information Retrieval using industry-leading search providers.
    Based on the user's preference, the system interfaces with Serper (Google Search API) or DuckDuckGo. It fetches the top organic results, including titles, snippets, and source URLs.
    We implemented a Provider Factory. This allows the system to remain modular—switching between a premium, high-accuracy engine (Google) and a privacy-focused or free alternative (DuckDuckGo) without changing the core logic.
    
        
### 3- Content Extraction & Semantic Chunking:
Once the links are gathered, the system performs scraping and text processing . We use Trafilatura to extract the core content and then apply a RecursiveCharacterTextSplitter to divide the text into manageable segments.
#### Why do we do this?
    * Context Window Optimization: Large Language Models (LLMs) have a limited memory for a single request. Sending an entire webpage (which may contain 10,000+ tokens) can exceed these limits, causing the model to lose information or crash.
    * Token Efficiency & Latency: Processing fewer tokens results in faster response times (lower latency) and significantly reduces API costs (Cost-Efficiency).

### 4- Final Synthesis:
The final stage is the "Knowledge Consolidation" phase, where the LLM acts as a senior researcher to produce the final output.
    * We force the model to rely only on the provided search results. If the information isn't there, the model is instructed to say "I don't know," ensuring high Faithfulness to the data.
    * We enforce Markdown formatting to ensure the data is human-readable, using bullet points, bold text for key terms, and clickable hyperlinks for sources. This transforms raw text into a professional Research Report.
    
### technical considerations: Why "Simplest Flow" instead of LangGraph?
Currently, the project uses a Linear Flow (Step 1 -> Step 2 -> Step 3). We could use LangGraph to make the Agent more dynamic (where the Agent decides every second which tool to use), but I chose the Simplest Flow because:
    Stability: It's faster and more predictable.
    Google Limits: Dynamic Agents (Reasoning Agents) make many API calls, which can quickly hit the limits of the Free/Flash tiers.


### How to Run the Project
Install Requirements:
    `pip install -r requirements.txt`

Set up your `.env` file: Add your GOOGLE_API_KEY, SERPER_API_KEY, and OPENROUTER_API_KEY.

Start the Server (FastAPI):
    `uvicorn app.main:app --host 0.0.0.0 --port 8080`

Start the UI (Streamlit):
    `streamlit run app/ui.py`

Live Examples:
     For a full gallery of research reports and test cases, see `Examples.md`.