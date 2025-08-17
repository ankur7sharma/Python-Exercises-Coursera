
def computepay(hours, rate_per_Hr):
    hours = float(hours)
    rate_per_Hr = float(rate_per_Hr)
    
    if hours <= 40 :
        gross_pay = hours * rate_per_Hr
    else:
        gross_pay = (40 * rate_per_Hr) + ((hours - 40) * (rate_per_Hr * 1.5))
    
    return gross_pay

hours_input = input("Enter no of hours: ")
rate_per_Hr_input = input("Enter rate per hour: ")
p = computepay(hours_input, rate_per_Hr_input)
print ("Pay", p)
