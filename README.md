# Ecom AI Chatbot

A local AI chatbot that answers business questions on 100,000+ real e-commerce orders.
No cloud. No paid APIs. Completely free.

## Architecture

Raw CSVs → DuckDB → dbt (staging + marts) → schema.yml (semantic layer) → LangChain + Llama 3 → Streamlit

## Stack

| Layer | Tool |
|---|---|
| Database | DuckDB |
| Data Modeling | dbt Core |
| Semantic Layer | dbt schema.yml |
| LLM | Llama 3 (via Ollama) |
| Orchestration | LangChain |
| Interface | Streamlit |

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/ecom-ai-chatbot.git
cd ecom-ai-chatbot
```

### 2. Create virtual environment
```bash
py -3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Download dataset
Download the [Olist Brazilian E-commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and place CSVs in the `data/` folder.

### 4. Install and start Ollama
Download from [ollama.com](https://ollama.com) and run:
```bash
ollama pull llama3
ollama serve
```

### 5. Load data and run dbt
```bash
python load_data.py
cd dbt_project
dbt run
cd ..
```

### 6. Start the chatbot
```bash
streamlit run chatbot/app.py
```

## Example Questions

- Which product category makes the most revenue?
- What is the average delivery time?
- Which sellers have the best ratings?
- How many orders were canceled?

## Key Learnings

- Strong data modeling is the foundation of any AI chatbot
- A well defined dbt semantic layer outperforms complex vector database setups for structured data
- AI answers what the data contains — strategy and judgment still belong to the analyst