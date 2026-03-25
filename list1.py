import random
cse7=[]
for i in range(250):
    n=random.randint(1,1000)
    cse7.append(n)
print(cse7)
print("min:",min(cse7))
print("max:",max(cse7))
print("average:", (sum(cse7)//len(cse7)))
c=0
for i in cse7:
    if i%2==0:
        c=c+1
print("even n.o are:",c)        
    