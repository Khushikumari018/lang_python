a=6
b=9
c=17
def func(a,b,c):
   if(a>b):
      if(a>c):
         print("a is greater")
      else:
         print("c is greater")
   else:
      if(b>c):
         print("b is greater")
      else:
         print("c is greater")

func(a,b,c)