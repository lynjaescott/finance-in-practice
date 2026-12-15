"""Offline synthetic bank import. Suggestions require explicit approval."""
import csv
from decimal import Decimal
from engine import classify, post

def review(db, path):
    seen=set(); results=[]
    with open(path,newline='',encoding='utf-8') as f:
        for row in csv.DictReader(f):
            key=row['reference']; amount=Decimal(row['amount'])*100
            if not amount.is_finite() or amount!=amount.to_integral_value() or not amount or not key: raise ValueError('Invalid bank row')
            cents=int(amount); category=classify(row['description'],cents)
            duplicate=key in seen or db.execute('SELECT 1 FROM entries WHERE id=?',(key,)).fetchone() is not None
            seen.add(key)
            results.append(dict(reference=key,description=row['description'],day=row['date'],cents=cents,category=category,status='Duplicate' if duplicate else 'Suggested' if category else 'Review required'))
    return results

def approve(db,row):
    if row['status']!='Suggested' or row['cents']>=0: raise ValueError('Not eligible')
    n=-row['cents']; post(db,row['reference'],row['day'],row['description'],[(row['category'],n,0),('Cash',0,n)])
