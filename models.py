"""Illustrative financial decision models; no actual company outcomes."""
def working_capital(annual_credit_sales, current_dso, target_dso):
    return annual_credit_sales/365*(current_dso-target_dso)
def salon_margin(price, variable_cost, monthly_services, fixed_cost):
    contribution=price-variable_cost
    return {'monthly_profit':contribution*monthly_services-fixed_cost,'break_even_services':fixed_cost/contribution if contribution>0 else None}
def grant_budget(award, eligible_spend):
    if award<=0 or eligible_spend<0: raise ValueError('Invalid budget')
    return {'remaining':award-eligible_spend,'utilization':eligible_spend/award}
def automation_value(volume, minutes, eligible_fraction, oversight_hours, hourly_cost):
    return (volume*minutes/60*eligible_fraction-oversight_hours)*hourly_cost*12
