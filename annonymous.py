#anonymous function
#are nameless functions and we use a keyword called as lambda to create anonymous function
#write a function to cal 2*x+5 where x=5
'''def f(x):
    print(2*x+5)
f(5)'''

'''def f():
    x=int(input("enter the value"))
    print(2*x+5)
f()'''

#syntax
#a=lambda arguments:expression
'''a=lambda x:2*x+5
print(a(5))'''

'''a=int(input("enter the value"))
b=lambda x:2*x+5
print(b(a))'''


'''mul=lambda a,b:a*b
print(mul(2,10))'''
'''mul=lambda a,b:a*b    
a=int(input("enter a value"))
b=int(input("enter b value"))
print(mul(a,b))'''


'''a="codegnan"
b=lambda a:a.upper()
print(b(a))'''


'''a=lambda a:a.upper()
print(a("codegnan"))'''


'''a=input("data")
b=lambda a:a.upper()
print(b(a))'''

#a="python course"
'''a=lambda a:a.title()
print(a("python course))'''


'''fullname = lambda fname, lname: fname.title() + " " + lname.title()
fname = input("Enter first name: ")
lname = input("Enter last name: ")
print("Full Name:", fullname(fname, lname))'''


'''fname,lname=[str(x) for x in input().split(",")]
fullname=lambda fname,lname:(fname+" "+lname).title()
print(fullname(fname,lname))'''

'''a=lambda x,y:x+y
print(a(100,2))'''


# filter()
'''a=[10,30,40,55,67,89,90,95,97,100]
for i in a:
    if i%2==0:
     print(i)
     
b=list(filter(lambda a:a%2==0,a))
print(b)'''



#[],(),{},set()
'''a=[]
print(type(a))

b=()
print(type(b))

c={}
print(type(c))

d=set()
print(type(d))'''

'''a=[[],(),{},set()," ",None,3,3.5,4+5j,"python",True,False]
b=list(filter(None,a))
print(b)'''


#map()
#each object from a collection and forms a new collection
#maintain equal values
'''a=[10,4,6,8,30,50,100,25]
b=[1,3,5,7,90,57,36,24]
c=list(map(max,a,b))
print(c)
d=list(map(min,a,b))
print(d)'''

a=input("data1")
b=input("data2")
print(a+b)

'''a,b=[x for x in input("enter tha names").split(",")]
print(a+b)

a,b=input("enter the names").split(",")
print(a+b)


a=int(input("a value"))
b=int(input("b value"))
print(a+b)


a,b=[int(x) for x in input("enter the values").split(",")]
print(a+b)

a,b=int(input("enter the values").split(","))
print(a+b)#error

a,b=map(int,input("enter the values").split(","))
print(a+b)

a=list(map(int,input("enter the values").split(",")))
print(a)
print(type(a))'''


a=list(map(eval,input("enter the values").split(",")))
print(a)
print(type(a))














