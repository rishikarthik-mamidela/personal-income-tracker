"""Run with: streamlit run app.py"""
from datetime import date
import pandas as pd
import streamlit as st
from database import (initialize, add_transaction, get_transactions,
                      update_transaction, delete_transaction, summarize, csv_report)

st.set_page_config(page_title='SpendWise | Income & Expense Tracker', page_icon='💰', layout='wide')
initialize()
st.title('SpendWise')
st.caption('Personal income & expense tracker · Private local SQLite database')
if 'notice' in st.session_state:
    st.success(st.session_state.pop('notice'))

# Streamlit reruns this script when a widget changes. Forms group inputs together.
with st.sidebar:
    st.header('Add transaction')
    with st.form('add', clear_on_submit=True):
        kind = st.selectbox('Type', ['Income', 'Expense'])
        amount = st.number_input('Amount (₹)', min_value=0.0, step=1.0, format='%.2f')
        category = st.text_input('Category', placeholder='Salary, Food, Travel…', max_chars=60)
        day = st.date_input('Date', value=date.today())
        note = st.text_input('Note (optional)', max_chars=250)
        if st.form_submit_button('Save transaction', type='primary'):
            try:
                add_transaction(kind, amount, category, day, note)
                st.session_state.notice = 'Transaction saved.'
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
    st.divider()
    st.caption('Data stays in tracker.db on this computer. Single-user app; no login or bank connection.')

all_rows = get_transactions()
months = sorted({r['tx_date'][:7] for r in all_rows} | {date.today().strftime('%Y-%m')}, reverse=True)
month = st.selectbox('Report period', ['All time'] + months)
rows = all_rows if month == 'All time' else get_transactions(month)
income, expenses, balance, categories = summarize(rows)
cols = st.columns(3)
for col, label, value in zip(cols, ['Total income', 'Total expenses', 'Net savings'], [income, expenses, balance]):
    col.metric(label, f'₹{value / 100:,.2f}')

left, right = st.columns(2)
with left:
    st.subheader('Expense breakdown')
    if categories:
        chart = pd.DataFrame({'Category': list(categories), 'Amount (₹)': [v / 100 for v in categories.values()]})
        st.bar_chart(chart, x='Category', y='Amount (₹)')
    else:
        st.info('No expenses in this period.')
with right:
    st.subheader('Income vs expenses')
    if rows:
        st.bar_chart(pd.DataFrame({'Type': ['Income', 'Expense'], 'Amount (₹)': [income/100, expenses/100]}), x='Type', y='Amount (₹)')
    else:
        st.info('Add your first transaction from the sidebar.')

st.subheader('Transaction history')
if rows:
    display = pd.DataFrame([{'ID': r['id'], 'Type': r['kind'], 'Amount (₹)': r['amount_paise']/100,
                             'Category': r['category'], 'Date': r['tx_date'], 'Note': r['note']} for r in rows])
    st.dataframe(display, hide_index=True, use_container_width=True)
    st.download_button('Download CSV report', csv_report(rows).encode('utf-8-sig'),
                       file_name='transactions.csv', mime='text/csv')
else:
    st.caption('No transactions to display.')

if rows:
    st.subheader('Edit or delete a transaction')
    selected = st.selectbox('Select record', rows, format_func=lambda r: f"#{r['id']} · {r['tx_date']} · {r['category']} · ₹{r['amount_paise']/100:,.2f}")
    tx_id = selected['id']
    with st.form(f'edit_{tx_id}'):
        a, b = st.columns(2)
        new_kind = a.selectbox('Type', ['Income', 'Expense'], index=['Income', 'Expense'].index(selected['kind']))
        new_amount = b.number_input('Amount (₹)', min_value=0.0, value=selected['amount_paise']/100, step=1.0, format='%.2f')
        new_category = a.text_input('Category', value=selected['category'], max_chars=60)
        new_date = b.date_input('Date', value=date.fromisoformat(selected['tx_date']))
        new_note = st.text_input('Note', value=selected['note'], max_chars=250)
        if st.form_submit_button('Save changes'):
            try:
                update_transaction(tx_id, new_kind, new_amount, new_category, new_date, new_note)
                st.session_state.notice = 'Transaction updated.'
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
    confirm = st.checkbox('Confirm deletion of this record', key=f'confirm_{tx_id}')
    if st.button('Delete transaction', disabled=not confirm, key=f'delete_{tx_id}'):
        try:
            delete_transaction(tx_id)
            st.session_state.notice = 'Transaction deleted.'
            st.rerun()
        except ValueError as exc:
            st.error(str(exc))
