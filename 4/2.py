sub1 = int(input("enter marks of subject1"))
sub2 = int(input("enter marks of subject1"))
sub3 = int(input("enter marks of subject1"))

total=sub1+sub2+sub3
percentage=total/3
if(sub1<33 or sub2<33 or sub3<33):
    print("fail")
elif(percentage<40):
    print("fail")
else:
    print("pass")
