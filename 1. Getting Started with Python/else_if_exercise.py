score = input("Enter a score between 0.0 and 1.0: ")
score = float(score)

try:
    if score < 0.0 or score > 1.0:
        print("Score is out of range.")
    else:
        if score >= 0.9:
            grade = 'A'
        elif score >= 0.8:
            grade = 'B'
        elif score >= 0.7:
            grade = 'C'
        elif score >= 0.6:
            grade = 'D'
        else:
            grade = 'F'
    
    print(grade)
except:
    print("Invalid value entered")


def addtwo(a, b):
    added = a + b
    return a

x = addtwo(2, 7)
print(x)


