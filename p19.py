#19) Python programs to print patterns 
#1   
#22   
#333   
#4444   
#55555 
for i in range(1, 6): 
print(str(i) * i) 
#A   
#A B   
#A B C   
#A B C D   
#A B C D E 
for i in range(1, 6): 
for j in range(65, 65+i): 
print(chr(j), end=" ") 
print() 
#*****   
#****   
#***   
#**   
#* 
for i in range(5, 0, -1): 
print("*" * i) 
(20) Python program demonstrating tuple 
functions/methods 
t = (5, 3, 8, 6, 3) 
print("Tuple:", t) 