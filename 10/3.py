num = int(input("enter  a number:"))
table=[num*i for i in range(1,11)]
print(table)
with open ("./10/4.txt","w") as f:
    f.write(str(table))


