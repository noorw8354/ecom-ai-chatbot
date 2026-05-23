import duckdb
import os
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from semantic_layer import load_semantic_context

# ── 1. Load semantic context from dbt schema.yml ──────────────────
YML_PATH = os.path.join("dbt_project", "models", "marts", "schema.yml")
SEMANTIC_CONTEXT = load_semantic_context(YML_PATH)
print("✅ Semantic layer loaded from dbt schema.yml")

# ── 2. Connect to Llama 3 via Ollama ─────────────────────────────
llm = OllamaLLM(model="llama3")
print("✅ Llama 3 connected")

# ── 3. Connect to DuckDB ──────────────────────────────────────────
def get_db_connection():
    return duckdb.connect("ecom.duckdb")

# ── 4. Generate SQL ───────────────────────────────────────────────
sql_prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a DuckDB SQL expert. Based on the schema below write a SQL query to answer the question.
Only use tables and columns that exist in the schema below.
Return ONLY the SQL query. No explanation, no markdown, no backticks.

Schema:
{context}

Question: {question}

SQL:"""
)

def generate_sql(question: str) -> str:
    prompt = sql_prompt.format(
        context=SEMANTIC_CONTEXT,
        question=question
    )
    sql = llm.invoke(prompt)
    return sql.strip()

# ── 5. Execute SQL ────────────────────────────────────────────────
def execute_sql(sql: str):
    try:
        conn = get_db_connection()
        result = conn.execute(sql).fetchdf()
        conn.close()
        return result, None
    except Exception as e:
        return None, str(e)

# ── 6. Format answer ──────────────────────────────────────────────
answer_prompt = PromptTemplate(
    input_variables=["question", "sql", "result"],
    template="""
You are a helpful data analyst. Answer the question in plain English based on the result.
Be concise and highlight the key insight.

Question: {question}
SQL: {sql}
Result: {result}

Answer:"""
)

def format_answer(question: str, sql: str, result) -> str:
    prompt = answer_prompt.format(
        question=question,
        sql=sql,
        result=result.to_string()
    )
    return llm.invoke(prompt)

# ── 7. Main pipeline ──────────────────────────────────────────────
def ask(question: str) -> dict:
    print(f"\nQuestion: {question}")

    # Generate SQL
    sql = generate_sql(question)
    print(f"Generated SQL:\n{sql}")

    # Execute SQL
    result, error = execute_sql(sql)
    if error:
        return {"question": question, "sql": sql, "error": error}

    # Format answer
    answer = format_answer(question, sql, result)

    return {
        "question": question,
        "sql": sql,
        "result": result,
        "answer": answer
    }