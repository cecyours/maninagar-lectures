# Jayendra, Siddhraj, nikhil, priyanshu

a = 10
b = 20
expr1 = a > b 
expr2 = a < b 
expr3 = (a < b) and (b > 15) 
expr4 = (a > b) or (b > 15) 
expr5 = not (a < b) 
print(expr1, expr2, expr3, expr4, expr5)

# Truth Tables
for A in [True, False]:
    for B in [True, False]:
        print(f"A={A}, B={B}, A and B={A and B}")
        
# OR Operator
for A in [True, False]:
    for B in [True, False]:
        print(f"A={A}, B={B}, A or B={A or B}")
        
# NOT Operator
for A in [True, False]:
    print(f"A={A}, not A={not A}")
    
A = True
B = False
C = True
result = (A and B) or (not C)
print("Result:", result)