from measure import percent_change

print("Asha duplicates:", percent_change(52500, 102500))
print("Meera NULLs:", percent_change(51000, 1000))
print("Ravi NULLs:", percent_change(4300, None))
print("Kiran unchanged:", percent_change(2000, 2000))
from measure import risk_label

print("Asha 44.4:", risk_label(44.4))
print("Ravi 34.0:", risk_label(34.0))
print("Kiran 5.0:", risk_label(5.0))