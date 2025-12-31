# Write a Python program to: 
# 1. Create an array of angles in degrees: [0, 30, 45, 60, 90] 
# 2. Convert the angles into radians using NumPy 
# 3. Compute sin, cos, and tan values of the angles 
# 4. Display the results in tabular format 
import numpy as np
arr=np.array([0,30,45,60,90])
x=np.deg2rad(arr)
s=np.sin(x)
c=np.cos(x)
t=np.tan(x)
print(f"{"Angles":>9}{"radians":>9}{"sine":>9}{"cosine":>9}{"tan":>23}")
print("-"*63)
for a,e,b,c,d in zip(arr,x,s,c,t):
    print(f"{a:9.0f}{e:9.0f}{b:9.2f}{c:9.2f}{d:23.2f}")
    #9 is a width,f is decimal number ,9 is width&.4 after decimal 
    #four numbers
