# if

age = 20
if age >= 18:
    print("You are eligible to vote.")
   
# if else 
num = 89

if num % 2  == 0:
    print("even")
else:
    print("odd")
    
    
# elif

marks = int(input("Enter marks:"))

if marks >= 90 and marks <= 100:
    print("Grade A")
elif marks >= 80 and marks <= 90:
    print("Grade B")
elif marks >= 70 and marks <= 80:
    print("Grade C")
elif marks >= 60 and marks <= 40:
    print("Grade D")
else:
    print("Fail")
    
    
# Nested if

age = 25
citizen = True

if age >= 18:
    if citizen:
        print("Eligible to vote")
    else:
        print("Not a citizen")
else:
    print("Underage")

    