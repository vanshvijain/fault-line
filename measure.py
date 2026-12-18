def percent_change(clean, damaged):
    if clean is None:
        return None
    if damaged is None:
        return -100.0
    if clean == 0:
        return 0.0 if damaged == 0 else 100.0
    return float((damaged - clean) / clean) * 100
def risk_label(average_change):
    size = abs(average_change)
    if size < 10:
        return "LOW"
    if size < 40:
        return "MEDIUM"
    return "HIGH"