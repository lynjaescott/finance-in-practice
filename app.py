import streamlit as st
import pandas as pd
from engine import *
st.set_page_config(page_title='Financial Intelligence Suite',layout='wide')
st.title('Financial Intelligence Suite')
st.caption('Synthetic data only • AI-assisted prototype • not production accounting software')
org=st.sidebar.selectbox('Organization',list(PROFILES),format_func=lambda x: 'Salon / small business' if x=='Small business' else x)
profile=PROFILES[org]
st.header(profile['name'])
st.caption(profile['focus']+' • Fictional organization')
if org not in st.session_state: st.session_state[org]=demo(org)
db=st.session_state[org]
def usd(c): return f'${c/100:,.2f}'
def table(lines): st.dataframe(pd.DataFrame([(a,d/100,c/100) for a,d,c in lines],columns=['Account','Debit ($)','Credit ($)']),hide_index=True)
tabs=st.tabs(['Overview','Transactions','Ledger','Payroll','FP&A','Grant budget' if org=='Nonprofit' else 'Industry analysis'])
with tabs[0]:
    s=statements(db)
    for col,(k,v) in zip(st.columns(3),list(s.items())[:3]): col.metric(k.title(),usd(v))
    st.subheader('Balance sheet / net assets'); st.write({k:usd(s[k]) for k in ['assets','liabilities','equity']}); st.write('Balanced:',s['assets']==s['liabilities']+s['equity'])
with tabs[1]:
    st.caption('Enter fictional bank activity; confirm no existing entry before posting. Positive deposits require explicit classification.')
    key=st.text_input('Unique bank reference','bank-001'); desc=st.text_input('Description','Adobe'); amount=st.number_input('Signed amount ($)',value=-59.99,step=0.01); cents=round(amount*100)
    suggested=classify(desc,cents); st.write('Suggested category:',suggested or 'Review required')
    choices=profile['outflow'] if cents<0 else profile['income']
    account=st.selectbox('Confirmed category',choices,index=choices.index(suggested) if suggested in choices else 0)
    confirmed=st.checkbox('I verified the source document and checked for an existing entry')
    lines=[(account,-cents,0),('Cash',0,-cents)] if cents<0 else [('Cash',cents,0),(account,0,cents)]
    table(lines)
    if st.button('Post transaction',disabled=not confirmed or not cents or not key):
        try: post(db,key,'2026-12-07',desc,lines); st.rerun()
        except (ValueError,sqlite3.IntegrityError) as e: st.error(str(e))
with tabs[2]:
    st.subheader('Trial balance'); b=balances(db); table([(a,max(v,0),max(-v,0)) for a,v in b.items()]); st.write('Net debits less credits:',usd(sum(b.values())))
    st.subheader('Journal detail'); rows=db.execute('SELECT day,memo,account,debit/100.0,credit/100.0 FROM entries JOIN lines ON id=entry_id').fetchall(); df=pd.DataFrame(rows,columns=['Date','Memo','Account','Debit','Credit']); st.dataframe(df); st.download_button('Export journal CSV',df.to_csv(index=False),'journal.csv')
with tabs[3]:
    st.caption('Import-equivalent payroll totals; no tax calculation or payment processing.')
    pkey=st.text_input('Payroll batch ID','pay-001'); vals=[round(st.number_input(label,min_value=0.0,value=v,step=100.0)*100) for label,v in [('Gross wages',float(profile['payroll'])),('Employee withholding',profile['payroll']*.2),('Benefits deductions',profile['payroll']*.05),('Employer taxes',profile['payroll']*.08)]]
    try:
        pl=payroll(*vals); table(pl)
        if st.button('Post payroll accrual'):
            try: post(db,pkey,'2026-12-07','Payroll accrual',pl); st.rerun()
            except sqlite3.IntegrityError: st.error('Batch ID already exists')
    except ValueError as e: st.error(str(e))
with tabs[4]:
    budget=st.number_input('Revenue budget ($)',min_value=0.0,value=float(profile['budget']),key=org+'budget'); actual=statements(db)['revenue']/100; st.metric('Revenue variance',f'${actual-budget:,.2f}')
    receipts=st.number_input('Weekly cash receipts ($)',min_value=0.0,value=float(profile['receipts']),key=org+'receipts'); payments=st.number_input('Weekly cash payments ($)',min_value=0.0,value=float(profile['payments']),key=org+'payments'); cash=balances(db).get('Cash',0); st.line_chart(pd.DataFrame({'Base':[v/100 for v in forecast(cash,round(receipts*100),round(payments*100))],'Downside':[v/100 for v in forecast(cash,round(receipts*80),round(payments*100))]},index=range(1,14))); st.caption('Constant weekly cash assumptions; downside receipts 20% lower.')
with tabs[5]:
    b=balances(db)
    if org=='Small business':
        st.metric('Service revenue',usd(-b.get('Service revenue',0)))
        st.metric('Retail gross profit',usd(-b.get('Product sales',0)-b.get('Cost of goods sold',0)))
        st.metric('Owner withdrawals',usd(b.get('Owner draws',0)))
    elif org=='Corporate':
        st.metric('Outstanding receivables',usd(b.get('Receivables',0)))
        st.metric('Inventory',usd(b.get('Inventory',0)))
        st.metric('Trade payables',usd(-b.get('Payables',0)))
    else:
        st.metric('Program expenses',usd(b.get('Program expenses',0)))
        st.caption('Illustrative grant budget tracker, independent of ledger; not restriction-release accounting.')
        award=st.number_input('Grant budget ($)',min_value=1.0,value=500000.0); spent=st.number_input('Eligible spending ($)',min_value=0.0,value=270000.0); st.metric('Remaining budget',f'${award-spent:,.2f}'); st.progress(min(1,spent/award)); st.write(f'{spent/award:.1%} utilized')
