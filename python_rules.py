#age = int(input("Enter age: ") )
#Sum = 1 + age
#print(f"AGE:{Sum}")

age = input("Enter age: ") # without int it doessnot work if i put 20 here by default then it will work
Sum = 1+age
print(f"Sum:{Sum}")

#  C++ uses `{}` to group code blocks together Python throws away curly braces and uses indentation (spaces) to know which lines belong inside an `if`, `elif`, or `else` block.
# example `print("Done")` after for loop line at the bottom of section 1C. Because it isn't indented, it is outside the `if/else` structure and runs *every single time*, regardless of whether the student passed or failed.

# Short-Circuit Evaluation ("Lazy" Python)
#  In a statement like `if A and B:`, both sides must be true. If Python checks `A` and sees it is `False`, it stops immediately and ignores `B`—why waste energy checking the second part when the whole statement is already doomed to be `False`?

