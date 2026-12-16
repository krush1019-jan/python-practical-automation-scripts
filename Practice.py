p1=float(input("Enter price of p1: "))
p2=float(input("Enter price of p2: "))
p3=float(input("Enter price of p3: "))
totaln= p1 + p2 + p3
average= (p1+p2+p3)/3
print(f"Total Amount = ", totaln)
print(f"Average Amount = ", average)



#take a superhero name and check if it starts with 'S'/'s' or not

name = input("Enter a superhero name: ")
print ((lambda x: x.startswith(('S', 's')))(name))





