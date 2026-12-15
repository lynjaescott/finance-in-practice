from engine import demo, statements
from workflow import review, approve
from models import *
if __name__=='__main__':
    db=demo('Small business')
    for row in review(db,'demo_data/bank.csv'): print(row['description'],row['status'])
    print('Salon monthly contribution model:',salon_margin(100,40,200,6000))
    print('Corporate potential cash release:',working_capital(25000000,62,38))
    print('Nonprofit grant budget:',grant_budget(500000,270000))
    print('Annual modeled labor capacity value:',automation_value(2000,3,.85,8,45))
    db.close()
