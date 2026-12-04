Physics = int(input("Enter the Physics marks out of 100"))
Actuating = int(input("Enter the Actuating marks out of 100"))
OOPs = int(input("Enter the OOPs marks out of 100")) #OOPs = int() the way to ake imput for three subject OOPs = int(input())
# Average 
Total = Physics + Actuating + OOPs
Average = Total / 3

# grading  # "if / elif/else :"
if Average >= 80:
    grade = 'A+ (Excellent)'
elif Average >= 70:
    grade = 'A (Good)'
elif Average >= 60:
    grade = 'B (Fair)'
else:
    grade = 'Fail'
    
 # without it the grading system is still not coorect as any subject containg less then 50 is not considered as fail 
if Physics < 50 or Actuating < 50 or OOPs < 50 :
  grade = 'Fail'

# To check fail and pass subject 
Subjects = [("Physics", Physics), ("Actuating", Actuating) ,("OOPs", OOPs)] # list with three tuples with ub name and sub marks 
failed = [name for name , marks in Subjects if marks < 50] # technique list comprehension the way to write regular for loop in one line 
Passed = [name for name , marks in Subjects if marks >= 50] # name for name , marks in Subjects  : tuple unpacking 
## regular for loop ## 
#Failed []
#for name , marks in Subjects:
#  if marks < 50:
#    Failed .append (name)
if failed :
    grade = "F"  
    
print(f"Average : {Average}")  # Print Function #print(f"x:{x}")
print(f"Grade : {grade}") 
if failed :
    print(f"Failed Subject : {','.join(failed)}")
    print(f"Passed Subject : {','.join(Passed)if Passed else None}")
    
print("Done")