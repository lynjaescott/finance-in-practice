"""Accounting engine. All monetary values are integer cents."""
import sqlite3
from datetime import date
ACCOUNTS={'Cash':'Asset','Receivables':'Asset','Equipment':'Asset','Payables':'Liability','Payroll taxes payable':'Liability','Benefits payable':'Liability','Wages payable':'Liability','Capital':'Equity','Revenue':'Revenue','Restricted support':'Revenue','Rent':'Expense','Software':'Expense','Supplies':'Expense','Wages':'Expense','Employer taxes':'Expense'}
def connect(path=':memory:'):
    db=sqlite3.connect(path, check_same_thread=False)
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript('CREATE TABLE IF NOT EXISTS entries(id TEXT PRIMARY KEY, day TEXT NOT NULL, memo TEXT NOT NULL); CREATE TABLE IF NOT EXISTS lines(entry_id TEXT REFERENCES entries(id), account TEXT NOT NULL, debit INTEGER NOT NULL CHECK(debit>=0), credit INTEGER NOT NULL CHECK(credit>=0), CHECK((debit>0 AND credit=0) OR (credit>0 AND debit=0)));')
    return db

def post(db, key, day, memo, lines):
    date.fromisoformat(day)
    if not lines or any(a not in ACCOUNTS or type(d) is not int or type(c) is not int or min(d,c)<0 or (d>0)==(c>0) for a,d,c in lines): raise ValueError('Invalid journal lines')
    if sum(d for a,d,c in lines)!=sum(c for a,d,c in lines): raise ValueError('Unbalanced entry')
    with db:
        db.execute('INSERT INTO entries VALUES (?,?,?)',(key,day,memo))
        db.executemany('INSERT INTO lines VALUES (?,?,?,?)',[(key,*line) for line in lines])

def classify(description, cents):
    # Suggestions only: confirm business purpose and existing records before posting.
    if cents<0:
        for word,account in [('adobe','Software'),('rent','Rent'),('office depot','Supplies'),('merchant fee','Merchant fees'),('salon supplies','Supplies')]:
            if word in description.lower(): return account
    return None

def balances(db, end='9999-12-31', start='0001-01-01'):
    return dict(db.execute('SELECT account,SUM(debit-credit) FROM lines JOIN entries ON entries.id=lines.entry_id WHERE day BETWEEN ? AND ? GROUP BY account',(start,end)))

def statements(db):
    b=balances(db); totals={t:sum(v for a,v in b.items() if ACCOUNTS[a]==t) for t in set(ACCOUNTS.values())}
    revenue=-totals['Revenue']; expenses=totals['Expense']; net=revenue-expenses
    return {'revenue':revenue,'expenses':expenses,'net':net,'assets':totals['Asset'],'liabilities':-totals['Liability'],'equity':-totals['Equity']+net}

def payroll(gross, withholding, benefits, employer):
    if any(type(x) is not int or x<0 for x in (gross,withholding,benefits,employer)) or gross<=0 or withholding+benefits>gross: raise ValueError('Invalid payroll amounts')
    return [(a,d,c) for a,d,c in [('Wages',gross,0),('Employer taxes',employer,0),('Payroll taxes payable',0,withholding+employer),('Benefits payable',0,benefits),('Wages payable',0,gross-withholding-benefits)] if d or c]

def forecast(cash, receipts, payments, weeks=13):
    result=[]
    for i in range(weeks):
        cash+=receipts-payments; result.append(cash)
    return result

# Industry-specific synthetic scenarios. Amounts below are dollars.
ACCOUNTS.update({'Service revenue':'Revenue','Product sales':'Revenue','Inventory':'Asset','Cost of goods sold':'Expense','Stylist commissions':'Expense','Owner draws':'Equity','Shareholder capital':'Equity','Donations':'Revenue','Program expenses':'Expense','Opening net assets':'Equity','Grant support':'Revenue','Merchant fees':'Expense'})
PROFILES={
 'Small business': {'name':'Maison Beauty Studio','focus':'Owner-operated salon','income':['Service revenue','Product sales','Capital','Receivables'],'outflow':['Rent','Software','Supplies','Inventory','Stylist commissions','Merchant fees','Owner draws','Payables'],'budget':30000,'receipts':7500,'payments':5800,'payroll':5000},
 'Corporate': {'name':'Aurelia Retail Group','focus':'Retail corporation','income':['Revenue','Shareholder capital','Receivables'],'outflow':['Rent','Software','Supplies','Inventory','Payables'],'budget':1300000,'receipts':300000,'payments':260000,'payroll':125000},
 'Nonprofit': {'name':'Community Roots Foundation','focus':'Community education nonprofit','income':['Donations','Grant support','Restricted support','Receivables'],'outflow':['Rent','Software','Supplies','Program expenses','Payables'],'budget':250000,'receipts':50000,'payments':42000,'payroll':30000}}

def demo(org):
    db=connect()
    def entry(k,m,debit,credit,dollars):
        post(db,k,'2026-12-01',m,[(debit,dollars*100,0),(credit,0,dollars*100)])
    if org=='Small business':
        entry('opening','Owner investment','Cash','Capital',40000)
        entry('services','Hair services','Cash','Service revenue',24000)
        entry('products','Retail product sales','Cash','Product sales',6000)
        entry('stock','Product purchases','Inventory','Cash',8000)
        entry('cogs','Products sold','Cost of goods sold','Inventory',3000)
        entry('rent','Salon lease','Rent','Cash',4500)
        entry('commission','Stylist commissions paid','Stylist commissions','Cash',9000)
        entry('draw','Owner withdrawal','Owner draws','Cash',2000)
    elif org=='Corporate':
        entry('opening','Shareholder investment','Cash','Shareholder capital',2000000)
        entry('sales','Wholesale invoices','Receivables','Revenue',1200000)
        entry('collection','Customer collections','Cash','Receivables',850000)
        entry('stock','Inventory on credit','Inventory','Payables',700000)
        entry('cogs','Merchandise sold','Cost of goods sold','Inventory',540000)
        entry('rent','Retail leases','Rent','Cash',90000)
    else:
        entry('opening','Opening unrestricted net assets','Cash','Opening net assets',200000)
        entry('donations','Individual donations','Cash','Donations',80000)
        entry('grant','Unconditional unrestricted grant','Cash','Grant support',150000)
        entry('program','Education program costs','Program expenses','Cash',95000)
        entry('rent','Community center lease','Rent','Cash',12000)
    return db
