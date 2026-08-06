import pandas as pd
import sqlite3

def run_pipeline(filepath):
    df = pd.read_excel(filepath)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Category'] = df['Category'].str.strip().str.title()

    conn = sqlite3.connect('finance.db')
    df.to_sql('transactions', conn, if_exists='replace', index=False)
    conn.commit()

    by_category = pd.read_sql("""
        SELECT Category, ROUND(SUM(Amount), 2) as total_spent
        FROM transactions WHERE "Transaction Type" = 'debit'
        GROUP BY Category ORDER BY total_spent DESC
    """, conn)

    print("Pipeline complete. Top spending categories:")
    print(by_category.head())
    conn.close()

if __name__ == "__main__":
    run_pipeline("personal_transactions.xlsx")
