hours = input("Enter hours: ")
rate = input("Enter rate per hour: ")

hours = float(hours)
rate = float(rate)

if hours > 40:
    regular_pay = rate * 40
    overtime_pay = (hours - 40) * (rate * 1.5)
    gross_pay = regular_pay + overtime_pay
else:
    gross_pay = hours * rate

print("Gross Pay: ",gross_pay)