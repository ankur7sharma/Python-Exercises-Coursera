# Q. Write a program which repeatedly reads numbers until the user enters "done". 
# Once "done" is entered, print out the total, count and average of the numbers. 
# If the user enters anything other than a number, detect their mistake using try and except and print an error message 
# and skip to next number.
# Example:-
# Enter a number: 4
# Enter a number: 5
# Enter a number: bad data 
# Invalid output
# Enter a number: 7
# Enter a number: done 
# 16 3 5.33333333333333

count_no = 0
total_no = 0

while True:
    line = input("Enter a number: ")
    if line == 'done':
        break
    try:
        number = float(line)
        count_no = count_no + 1
        total_no = total_no + number
        continue
    except:
        print("Invalid output")
        continue

if count_no>0:
    print(total_no, count_no, total_no/count_no)