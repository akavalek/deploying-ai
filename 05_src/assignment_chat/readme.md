# Maple — Toronto's Assistant for the FIFA 2026 World Cup  

Maple is an interactive assistant designed to help Visitors and Fans explore information related to the FIFA World Cup 2026 in Toronto. The goal of the chatbot is to:

- Assist with any questions related to the World Cup events in Toronto
- Real-time weather lookups  
- Natural conversation through a Gradio UI  

# Architecture Overview

Below is the full architecture of the Toronto 2026 Assistant (“Maple”), broken down into the required components. Each point includes the file name and the intention of that component.

1. Service 1 — Weather Service (API‑Backed Service)
See weather_service.ipynb. Provides real‑time weather forecasts for Toronto using the Open‑Meteo API. This service transforms raw API output into a user‑friendly summary.

2. Service 2 - Semantic Search Service (ChromaDB)
See semantic_service.ipynb. Allows Maple to answer deeper Toronto‑related questions by searching a local vector database.

3. Service 3 — Local MCP Server (Tool‑Based Service)
See folder titled mcp_server. Implements a custom MCP server exposing quick to access outputs for match info, mobility details and FAQs

4. Main Chat 
See main_chat.ipynb. This noteboook was intended to being all of the services together. The end state was to ensure user queries (through the Gradio UI) would get routed to the correct service (Weather, Semantic Search, MCP), or falls back to the LLM for general conversation. However, this is where I got stuck my chatbot never ended up working. 





