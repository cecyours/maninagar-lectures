for A in [True, False]:
    for B in [True, False]:
        print(f"A= {A}, B={B}, A and B= {A and B}")


for A in [True, False]:
    for B in [True, False]:
        print(f"A= {A}, B={B}, A or B= {A or B}")

for A in [True, False]:
    print(f"A={A}, not A={not A}")
    
    
A = True
B = False
C = True
result = (A and B) or (not C)
print("Result:", result)
