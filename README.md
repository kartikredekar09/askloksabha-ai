# AskLokSabha AI

AskLokSabha AI is a data analytics project that answers Lok Sabha election questions in simple English.

A user asks a question in English. The app converts it into SQL using Gemini API, checks that the query is read-only and safe, runs it on a SQLite database, and shows the answer in a Streamlit interface.

## Dataset
- 542 successful candidate records
- 20 columns
- One row per constituency

## Example questions
- How many total seats are there? — 542
- How many women winners are there? — 74
- How many seats did INC win in Maharashtra? — 13
- Which party won the most seats?

## How it works
1. Election dataset cleaned using Python and Pandas.
2. Clean data loaded into SQLite database `election.db`, table `successful_candidates`.
3. A knowledge base describes the table and columns for the AI.
4. User asks a question in simple English.
5. Gemini API converts the question into SQL.
6. App checks the query is read-only SELECT only.
7. Streamlit shows the answer and the SQL used.

## Tools used
- Python
- Pandas
- Gemini API
- SQLite
- Streamlit

## How to run
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```
Create a `.env` file with your own Gemini API key. Never share or commit your `.env` file.

## Author
Kartik Redekar  
LinkedIn: linkedin.com/in/kartik-redekar-2944a5294  
GitHub: github.com/kartikredekar09
