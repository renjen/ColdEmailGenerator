# Cold Mail Generator

A cold email generation tool built using **Groq LLMs**, **LangChain**, and **Streamlit**.  
This application helps service-based companies automatically generate **personalized cold emails** by extracting job listings from a company’s careers page and matching them with relevant portfolio links stored in a vector database.

---

## Overview

Hiring for senior technical roles is time-consuming and expensive. This tool automates the outreach process by:

- Extracting job listings from a company’s careers page
- Structuring job data into JSON format
- Matching job requirements with relevant portfolio projects using semantic search
- Generating tailored cold emails for business development outreach

---

## Example Scenario

- **Nike** is hiring a **Principal Software Engineer**
- **Atliq**, a software development services company, can provide a dedicated engineer
- A business development executive from Atliq wants to reach out to Nike with a personalized cold email
- This tool automatically generates that email based on the job description and relevant portfolio work

---

## Architecture

**High-level flow:**

1. User provides a careers page URL
2. LLM extracts job listings and converts them into structured JSON
3. Job descriptions are embedded and stored in a vector database
4. Relevant portfolio links are retrieved using semantic similarity
5. A second LLM generates a customized cold email

## Tech Stack
- Python
- Groq LLMs
- LangChain
- Streamlit
- Vector database (embeddings-based retrieval)
- Web scraping utilities


## Set-up
1. To get started we first need to get an API_KEY from here: https://console.groq.com/keys. Inside `app/.env` update the value of `GROQ_API_KEY` with the API_KEY you created. 


2. To get started, first install the dependencies using:
    ```commandline
     pip install -r requirements.txt
    ```
   
3. Run the streamlit app:
   ```commandline
   streamlit run app/main.py
   ```


---

## Project Structure

```text
.
├── app/
│   ├── main.py          # Streamlit UI and app entry point
│   ├── chains.py        # LangChain LLM pipelines
│   ├── portfolio.py    # Portfolio embedding + retrieval logic
│   ├── utils.py        # Helper utilities (scraping, parsing, etc.)
│   └── .env             # Environment variables (NOT committed)
├── requirements.txt
├── README.md
└── .gitignore

