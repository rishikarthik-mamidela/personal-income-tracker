# Interview guide — SpendWise

## Explain the execution flow
1. `st.set_page_config` configures the browser page. `initialize` creates the database table if it does not exist.
2. `st.form` groups input widgets; saving calls `add_transaction` only on submission.
3. `validate` checks the kind, amount, category and date. Decimal converts rupees to integer paise, avoiding floating-point errors in storage.
4. `connect` opens SQLite, commits successful work or rolls back failures, and closes the connection.
5. `INSERT` adds a row; `SELECT` reads rows; `UPDATE` edits; `DELETE` removes a row by its ID. The `?` placeholders bind values separately from the SQL string.
6. `get_transactions` optionally filters by YYYY-MM. `summarize` loops through rows, totals income/expense and groups expenses using a dictionary.
7. The dashboard uses Streamlit metrics and Pandas DataFrames for charts. `csv_report` writes values into an in-memory string for download.
8. Streamlit reruns the script on interaction; `st.rerun` refreshes the screen after a database change. `session_state` preserves the success notification across the rerun.

## Questions and answers
| Question | Answer |
|---|---|
| What is Streamlit? | Python framework for interactive browser apps; no separate HTML/CSS/JS needed for this project. |
| What is SQLite? | An embedded relational database stored in a local file. |
| What is CRUD? | Create, Read, Update, Delete. |
| What is a primary key? | A unique identifier for each row. |
| Why store paise? | Integer arithmetic preserves exact currency totals. |
| How is savings calculated? | Sum of income minus sum of expenses for selected period. |
| How do you avoid SQL injection? | Parameterized queries separate user values from SQL syntax. |
| Why use Pandas? | Convert data into structured tables for the charts and history. |
| What is CSV? | Comma-separated values; a portable tabular text format. |
| Do you use APIs? | No external services or custom REST APIs. Streamlit handles its internal browser-server communication. |
| What are the limitations? | Single user, no authentication, no bank sync. |
| How did you test? | Temporary SQLite database tests for persistence, totals, filtering, edit/delete, validation and CSV. Run the UI yourself and describe your own testing. |

## Practice explanation (after running and understanding)
This project is a local finance tracker that records income and expenses in SQLite. Streamlit provides the UI. The Python logic validates inputs, performs CRUD operations using SQL, calculates savings and groups expenses by category. Users can filter by month and export a CSV report. I can demonstrate persistence by restarting the app.

## Resume bullets (after personal implementation/testing)
- Built an interactive Python application to track income, expenses and monthly financial summaries.
- Implemented SQLite-based CRUD operations, expense visualization, period filtering and CSV report export.
- Tech Stack: Python, Streamlit, SQLite, SQL, Pandas.
