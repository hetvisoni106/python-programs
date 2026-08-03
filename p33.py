#(33) Palindrome Check 
def is_palindrome(s): 
return s == s[::-1] 
print(is_palindrome("madam"))

#(33) Recursive Factorial 
def factorial(n): 
if n == 0 or n == 1: 
return 1 
else: 
return n * factorial(n-1) 
print("Factorial of 5:", factorial(5)) 
