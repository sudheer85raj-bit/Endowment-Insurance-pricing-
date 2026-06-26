import math

def mitigation_point_case1(discount_rate, initial_risk_pct, life_years):
    """Case 1: constant risk, constant value. Returns Mitigation Point %."""
    r = discount_rate / 100
    q = initial_risk_pct / 100
    # PV of annuity-due (payments at start of each year)
    if r == 0:
        pv_factor = life_years
    else:
        pv_factor = (1 - (1 + r) ** -life_years) / r * (1 + r)
    mitigation_point = q * pv_factor * 100
    return round(mitigation_point, 1)

def mitigation_point_case2(discount_rate, initial_risk_pct, life_years, value_decrease_pct):
    """Case 2: constant risk, decreasing value."""
    r = discount_rate / 100
    q = initial_risk_pct / 100
    g = value_decrease_pct / 100   # annual value diminution
    # effective discount rate adjusted for value decline
    r_eff = (1 + r) / (1 - g) - 1
    if r_eff == 0:
        pv_factor = life_years
    else:
        pv_factor = (1 - (1 + r_eff) ** -life_years) / r_eff * (1 + r_eff)
    mitigation_point = q * pv_factor * 100
    return round(mitigation_point, 1)

def mitigation_point_case3(discount_rate, initial_risk_pct, life_years, risk_escalation_pct):
    """Case 3: increasing risk, constant value."""
    r = discount_rate / 100
    q = initial_risk_pct / 100
    e = risk_escalation_pct / 100   # annual risk escalation
    pv = 0
    for t in range(life_years):
        pv += q * (1 + e) ** t / (1 + r) ** t
    mitigation_point = pv * 100
    return round(mitigation_point, 1)
