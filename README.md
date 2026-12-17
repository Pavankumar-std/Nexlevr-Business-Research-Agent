

\# Business Research Agent



\## Project Overview

A Python-based AI research agent that collects publicly available company information, extracts webpage content, and generates concise business research reports using a locally running Qwen2.5:7B model.



\## Technologies Used

\- Python

\- Smolagents

\- LiteLLM

\- Ollama

\- Qwen2.5:7B

\- DuckDuckGo Search

\- Requests

\- BeautifulSoup



\## Features

\- Web search for company information

\- Webpage content extraction

\- Official website fallback

\- AI-generated business research reports

\- Source URL references

\- Identification of unverified information



\## Example Company

Zomato (Eternal)



\## Project Files

\- research\_tools.py – Search and webpage extraction

\- test\_research.py – Webpage extraction test

\- test\_ai.py – Local AI connection test

\- generate\_report.py – Business report generator

\- zomato\_research.txt – Extracted research

\- zomato\_business\_report.md – Generated business report



\## Run the Project



Install dependencies:



pip install smolagents litellm ddgs requests beautifulsoup4



Start Ollama and make sure Qwen2.5:7B is available.



Run:



python generate\_report.py



\## Note

This project uses a locally running AI model through Ollama. Research results depend on publicly accessible webpages. Extracted facts and citations should be checked against their original sources.



# Nexlevr-Business-Research-Agent
