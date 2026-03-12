#variable length arguments
'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7)
d=[5,6,7,8,9,10]
check(*d)
e={3,4,5,6,7}
check(*e)
f={"name":"naveen","city":"guntur"}
check(*f)'''

'''def check1(*a):
    d=2#creating a varible
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6)
check1(2,3,4,3.5,6.2,4.3)
check1(1,3,5,6.2,3.2,"naveen")'''

#kwargs(**)
'''def details(**a):
    print(a)
    print(type(a))
details()
d={"idons":[10,20,30],"names":["somanath","aditya","mahesh"],"status":["P","A","P"]}
details(**d)'''

''''def details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
details()
d={"idons":[10,20,30],"names":["somanath","aditya","mahesh"],"status":["P","A","P"]}
details(**d)'''

#both * and ** usage
'''def final(*a,**b):
    d=3
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("keys is",i)
        print("value is",j)
final()
data=(2,3,4,5,2.3,4.5)
final(*data)
details={"names":["naveen","chanty","sai"],"marks":[60,70,80]}
final(**details)
final(*data,**details)'''

#max ,min,sum
'''print(max(2,3,4,30))

print(min(3,4,50))

a=2,3,3,4,5,6,
print(sum(a))'''


#examples
a=int(input('enter no of students'))

      






