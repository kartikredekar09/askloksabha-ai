import os
from dotenv import load_dotenv
from google import genai
import sqlite3
import pandas as pd

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = "gemini-3.5-flash"

with open("knowledge_base.md", "r", encoding="utf-8") as file:
    KNOWLEDGE = file.read()


def make_sql(question):
    prompt = f"""
You are a SQLite expert.
Use only this knowledge base:

{KNOWLEDGE}

Rules:
- Write only one SELECT query.
- No explanation.
- No markdown.
- Put column names with spaces in double quotes.

Question: {question}
"""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )
    return response.text.strip()

def run_sql(sql):
    clean = sql.strip().rstrip(";")
    blocked = ["DELETE", "DROP", "UPDATE", "INSERT", "ALTER", "CREATE"]

    if not clean.upper().startswith("SELECT"):
        raise ValueError("Only SELECT is allowed")
    if ";" in clean or any(word in clean.upper() for word in blocked):
        raise ValueError("Unsafe SQL blocked")

    conn = sqlite3.connect("file:election.db?mode=ro", uri=True)
    result = pd.read_sql(clean, conn)
    conn.close()
    return result

if __name__ == "__main__":
    sql = make_sql("How many women winners are there?")
    print(sql)
    print(run_sql(sql))