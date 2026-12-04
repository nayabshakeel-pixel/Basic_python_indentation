unit = int(input("Enter the number of units consumed: "))

cost = 0 
line_Rent = 50

# Tier concept of billing

# 1st Tier 
# 1st 100 unit is of 5 dollar 
if unit <= 100:
    x1 = unit * 5
    cost = cost + x1
    print(f"Cost for first 100 units @ $5 : ${x1}")
else:
    x1 = 100 * 5  # Cost for first 100 units
    cost = cost + x1
    print(f"Cost for first 100 units @ $5 : ${x1}")
    
    #2nd Tier next 200 unit from 101 to 300 charge about 8$
    if unit <= 300:
        x2 = (unit - 100) * 8
        cost = cost + x2
        print(f"Cost for next {unit - 100} units @ $8 : ${x2}")
    else:
        x2 = 200 * 8  # Cost for next 200 units
        cost = cost + x2
        print(f"Cost for next 200 units @ $8 : ${x2}")
        
        #3rd Tier next 200 unit from 301 to 500 charge about 10$
        if unit <= 500:
            x3 = (unit - 300) * 10
            cost = cost + x3
            print(f"Cost for next {unit - 300} units @ $10 : ${x3}")
        else:
            x3 = 200 * 10 # Cost for next 200 units
            cost = cost + x3
            print(f"Cost for next 200 units @ $10 : ${x3}")
            

total_cost = cost + line_Rent
print(f"Line Rent : ${line_Rent}")
print(f"Total cost: ${total_cost}") 