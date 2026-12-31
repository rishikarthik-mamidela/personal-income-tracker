"""SQLite operations and calculations, independent of Streamlit."""
import csv
import io
import sqlite3
from contextlib import contextmanager
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

DB_PATH = Path(__file__).with_name('tracker.db')

@contextmanager
def connect(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def initialize(path=DB_PATH):
    with connect(path) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL CHECK(kind IN ('Income', 'Expense')),
            amount_paise INTEGER NOT NULL CHECK(amount_paise > 0),
            category TEXT NOT NULL,
            tx_date TEXT NOT NULL,
            note TEXT NOT NULL DEFAULT ''
        )''')


def validate(kind, amount, category, tx_date, note):
    if kind not in ('Income', 'Expense'):
        raise ValueError('Choose Income or Expense.')
    try:
        money = Decimal(str(amount))
        if not money.is_finite() or not (0 < money <= 100000000):
            raise ValueError('Amount must be positive and at most ₹10 crore.')
        paise = money * 100
        if paise != paise.to_integral_value():
            raise ValueError('Use at most two decimal places.')
    except InvalidOperation as exc:
        raise ValueError('Enter a valid amount.') from exc
    category, note = category.strip(), note.strip()
    if not category or len(category) > 60 or len(note) > 250:
        raise ValueError('Category is required (max 60 characters); note max 250.')
    day = date.fromisoformat(str(tx_date)).isoformat()
    return kind, int(paise), category, day, note


def add_transaction(kind, amount, category, tx_date, note='', path=DB_PATH):
    values = validate(kind, amount, category, tx_date, note)
    with connect(path) as conn:
        cursor = conn.execute('''INSERT INTO transactions
            (kind, amount_paise, category, tx_date, note) VALUES (?, ?, ?, ?, ?)''', values)
        return cursor.lastrowid


def update_transaction(tx_id, kind, amount, category, tx_date, note='', path=DB_PATH):
    values = validate(kind, amount, category, tx_date, note)
    with connect(path) as conn:
        cursor = conn.execute('''UPDATE transactions SET kind=?, amount_paise=?,
            category=?, tx_date=?, note=? WHERE id=?''', (*values, tx_id))
        if cursor.rowcount != 1:
            raise ValueError('Transaction not found.')


def delete_transaction(tx_id, path=DB_PATH):
    with connect(path) as conn:
        cursor = conn.execute('DELETE FROM transactions WHERE id=?', (tx_id,))
        if cursor.rowcount != 1:
            raise ValueError('Transaction not found.')


def get_transactions(month=None, path=DB_PATH):
    query = 'SELECT * FROM transactions'
    params = ()
    if month:
        query += ' WHERE substr(tx_date, 1, 7)=?'
        params = (month,)
    query += ' ORDER BY tx_date DESC, id DESC'
    with connect(path) as conn:
        return [dict(row) for row in conn.execute(query, params)]


def summarize(rows):
    income = sum(r['amount_paise'] for r in rows if r['kind'] == 'Income')
    expenses = sum(r['amount_paise'] for r in rows if r['kind'] == 'Expense')
    by_category = {}
    for row in rows:
        if row['kind'] == 'Expense':
            name = row['category']
            by_category[name] = by_category.get(name, 0) + row['amount_paise']
    return income, expenses, income - expenses, by_category


def csv_report(rows):
    def safe_cell(value):
        # Keep user-entered spreadsheet cells from being treated as formulas.
        if value.lstrip().startswith(('=', '+', '-', '@')):
            return "'" + value
        return value
    output = io.StringIO(newline='')
    writer = csv.writer(output)
    writer.writerow(['ID', 'Type', 'Amount (INR)', 'Category', 'Date', 'Note'])
    for r in rows:
        writer.writerow([r['id'], r['kind'], f"{Decimal(r['amount_paise']) / 100:.2f}",
                         safe_cell(r['category']), r['tx_date'], safe_cell(r['note'])])
    return output.getvalue()
