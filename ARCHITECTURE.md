1. ui.py (User Interface)
Creates the chat window using Streamlit.
Manages the Session State (to remember the chat during the session).
Sends the user's question to the FastAPI server.

2. main.py (API Server)
Uses FastAPI to create a web service.
Receives the ResearchRequest (query, history, and providers).
Calls the Agent's pipeline and returns the final report to the UI.

3. agent.py (The AI Logic)
Planning: Converts the user query into 3 search queries.
Memory: Manages the chat_history so the AI remembers previous messages.
Synthesis: Takes the search results and writes the final Markdown report.
Error Handling: Uses try-except to make sure the app doesn't crash if the AI fails.

4. tools.py (Utility Functions)
Search: Connects to Serper or DuckDuckGo to find links.
Scraping: Uses Trafilatura to download and clean text from websites.
Processing: Uses RecursiveCharacterTextSplitter to cut long texts into small chunks (to save tokens).