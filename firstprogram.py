("-"*58)
'''print("Learn python programming",7,True,3.14,sep='->')
x=10
y=20
print(x+y)'''
#documentation
"""print(print.__doc__)"""
#question 2.
"""x=y=z=50
print(x)
print(y)
print(z)
print((x),(y),(z))"""

#question 3. 
"""x=3.14
print(type(x))
x="10"
y=3.67
z='hello'
a=True
print(type(x))
print(type(y))
print(type(z))
print(type(a))"""

#question 4.
"""name=input("enter your name")
print("YOUR NAME IS",name)
age=input("enter your age")
print("YOUR AGE IS",age )"""

# sum=5+int("9")
# print(sum)




"""a=int(input("enter first number"))
b=int(input("enter your second number"))
c=int(input("enter your third number"))
d=int(input("enter your forth number"))
e=int(input("enter your fifth number"))
expression = a*b/c+d-e
print(int(expression))"""

'''name=(input("enter your name"))
print("welcome",name)
print(type(name))'''


"""x=5
print("value of x:" ,x)
print ("type of x:", type(x)) ,,-
x="hello"
print ("value of x:" , x)
print("type of x:", type(x))"""

""""x="python"
print(len(x))
d= "data"
s="science"
ds = d + s
print(ds)"""

"""name = "faisal"
name2 = "mayesha"
first_three1= name
first_three= name2
sum = first_three1[:3:]+first_three[:3:]
print(sum)"""

#input

#single line input
"""i,j,k=input("i="),input("j="),input("k=")"""


"""print("ENTER 2 NUMBER :")
A,B=int(input()) , int(input())
print(A+B)
print("enter 4 number")
a,b,c,d=int(input()),int(input()),int(input()),int(input())
exp=a+b-c*d
print(exp)"""

'''side=int(input("enter sq side"))
print("area",side**4)'''
'''("number:")
print("avg of a amd b",(a+b)/2)'''

#slicing
"""name="faisal"
print(name[:3])

str="faisal jamal"
print(str[:7])"""

#conditional statment(if,elif,else.)
"""
age=16

if(age >= 18):
    print("make licance")
elif(age <= 18):
    print("can't make")
    """

"""light = "green"
if(light=="red"):
    print("stop")
else:
     print("go")"""


#GRADE OF MARKS:
"""marks=int(input("enter marks :"))

if(marks >= 90):
    grade="A"
elif(marks >= 80 and marks < 90):
    grade ="B"
elif(marks >= 70 and marks < 80):
    grade="C"
elif(marks >= 60 and marks < 70):
    grade="D"
else:
    grade="fail"
print("grade of students ->", grade)"""









#ODD AND EVEN BY IF ELIF :
"""a=int(input("enter a number"))
print("*"*50)
print("You Enter is ",a)
print("-"*50)
if(a%2==0):
    print("Your entered number is even: ")
    print("-"*50)
elif((a%2)!=0):
   print("Your entered number is odd: ")"""

#AGE BASDE USING IF ELIF :
"""age=int(input("enter the age of person"))
if(age<=5):
    person="BABY"
elif(age>=5 and age<12):
    person="THE PERSON IS 'INFANT'"
else:
    person="young"
print("the person is:", person)"""

"""age=int(input("ENTER YOUR AGE: "))
if(age>=18):
    print("YOU CAN DRIVE")        
else:
    print("YOU CANNOT DRIVE")"""

"""age=int(input("ENTER YOUR AGE: "))
if(age<=10):
    YOU_CAN = "RUN"
elif(age>=18 and age<=30):
    YOU_CAN = "DRIVE"
elif(age>=40 and age<=60):
    YOU_CAN = "FLY"   
else:
    YOU_CAN = "DO ANY THINGS"  
print("SORRY YOU CAN : " , YOU_CAN )"""


'''marks=int (input("enter your marks :"))
if marks>=90:
    grade=  'A'
elif marks>=70:
    grade='B'
elif marks>=50:
    grade='C'
else:
    grade='fail'
print(grade)'''


#using if elif and else :-

"""winter=str(input("enter what you have : "))
#winter="no blancket no fire"
if winter=="blancket":
    print("congurlation")
elif winter==("no blancket"):
    print("burn fire")
else:
    print("do some things to save form winter")"""

                                                                                                                                                                                                                
#NESTING OF IF
"""age=int(input("PLEASE ENTER YOUR AGE :"))
c_s=int(input("PLEASE ENTER YOUR CREADIT SCORE :"))
a_i=float(input("PLEASE ENTER YOUR ANUAL INCOME :"))
if age>=18:
    if 18<= age <=60:
        if c_s >= 700:
            print("creadit score is good : YOU CAN APPLY : ")
        elif 600 < c_s < 700:    
            if a_i >= 50000.0:
                print("income limit is good : YOU CAN APPLY : ")
            else:
                print("YOUR INCOME IS LOW : YOU CANNOT APPLY : ")
        else:
            print("YOUR CREADIT SCORE IS LOW : YOU CANNOT APPLY : ")
    else:
        print("YOUR AGE ARE ELIGIBLE : YOU CAN APPLY : ")            
else:
    print("YOU ARE UNDER AGE : YOUCANNOT APPLY : ")"""     


 
"""x=int(input("entear a number"))
if x>=0:
    print("positive")
else:
    print("negative")"""    

      



#print("even" if int(input("enter a number: "))%2==0 else "odd")
'''x=int(input("enter a number: "))
if x%2==0:
    print("EVEN")
else:
    print("ODD")'''   


#LOOP (WHILE)
"""i= 1
while i<=100:
    print(i)
    i+=1

i=100
while i>=1:
    print(i)
    i-=1"""

"""i = 1
while i<=10:
    print(3*i)
    i+=1"""



"""a=int(input("enter a number"))
i = 1
while i<=10:
    print(a*i)
    i+=1"""
       
# L I S T :

"""marks = [45,56,68,80,53,66.6]
print(marks)
print(type(marks))
print(len(marks))
print(marks[0], marks[4])
print(marks[:4])
print(marks[-3:-1])
marks.append(67)
print(marks.sort())
marks.sort(reverse=True)
marks.insert(1,44)
# marks.remove()
print(marks)"""

"""list_1= [34,45,67,87,46,23]
print("LIST ELEMENT USING INDEXING")
print(('-')*20)
for i in range (len(list_1)):
    print("ELEMENT" ,i , "DATA : ", list_1[i])
print("SUM OF ELEMENT : " , sum(list_1))
print("-"*20)"""


'''list=[5,6,3,4,9,8]
print (list.append(1))
list.reverse()
print(list)'''

"""names=list(map(str,input("enter the name : ").split()))
print(names)"""

"""print ("enter the name ")
names=[]
names.append(input())
names.append(input())
names.append(input())
print(names)"""




#slicing in list
"""list=[14,35,65,37,87,96,45,77]
print("\t\tOUTPUT RESULT")
print(("*")*58)
print("DATA IN LIST     :      " , list)
print("FIRST TWO DATA   :      " , list [0:2])
print("LAST TWO DATA    :      " , list[6:8])
print("ODD PLACE DATA   :      " , list[0:8:2])
print("EVEN PLACE DATA  :      " , list[1:8:2])"""



# NATURAL NUMBER IN  ROW USING WHILE LOOP:
"""i=1
while (i<=10):
    print(i, end=" ")
    i+=1"""

#MULTIPLICATION OF 3 IN LIST THROUGH WHILE LOOP:
"""i=1
NUMBERS = []
while (i<=10):
    NUMBERS.append(3*i)
    i+=1
print(NUMBERS)"""

#STORE NATURAL NUMBER IN LIST THROUGH WHILE LOOP:
'''i=1
NUMBER=[]
while i<=10:
    NUMBER.append(i)
    i+=1
print(NUMBER)'''


#SEARCHING IN LOOP

'''list=[654,76,98,56,76,35,56,43,25]
i=0
while i<len(list):
    print(i)
    i+=1'''

'''list=[654,76,98,56,76,35,56,43,25]
i=0
while i<len(list):
    print(list[i])
    i+=1'''


"""list=[654,76,98,56,76,35,56,43,2]
i=2
while i<len(list):
    print(i, "=" ,list[i])
    i+=1"""

"""list=(654,76,98,56,76,35,56,43,2,35)
x=35
i=2
while i<len(list):
    if (list[i]==x):
        print(x,"found at index : ",i,)
        break
    else:
        print("searcing....")
    i+=1"""


"""list=(654,76,98,56,76,35,56,43,2,35)
x=35
i=0
while i<len(list):
    if (list[i]==x):
        i+=1
        continue
    
    print(i)
    i+=1"""

#MULTIPLICATION OF ANY NUMBER IN A LIST USING WHILE LOOP:
"""a=int(input("ENTER A NUMBER : "))
i=1
list=[]
while i<=10:
    list.append(a*i)
    i+=1
print(list)"""

# SUM OF ALL NATURAL NUMBER
'''n=int(input("enter a number"))
sum=0
i=1
while i<=n:
    sum+=i
    i+=1
print(sum)'''

'''a=int(input("\t\tenter a number"))
print("-"*50)
print("YOUR ENTERED NUMBER IS : " f'"{a}"')
print("*"*50)
i=1
sum=0
list=[]
while i<=10:
    list.append(a*i)
    list.sort(reverse=True)
    sum=sum+a*i
    i+=1
print(list)
print("-"*50)
print("SUM",[sum])'''



"""n=int(input("enter a number:-"))
i=1
list=[]
while i<=10:
    list.append(n*i)
    i+=1
print(list)"""
"""print(list)
while i<=10:
    list.append(n*i)
    i+=1
print(list.sort())
print(list)"""


"""print("*"*30)
n=int(input("enter any number :- "))
i=1
list=[]
odd=[]
even=[]
while i<=10:
    list.append(n*i)
    if n*i %2==0:
        even.append(n*i)
    else:
        odd.append(n*i) 
    i+=1   
print("table of your num:-",list)
print("EVEN:-" ,even)
print("ODD:-" ,odd)"""


#check prime number or not except 1.

"""num=int(input("enter a number"))
i=2
while i<=num-1:
    if num%i==0:
        print("not prime")
        break
    i+=1
else:
    print("prime")"""



#prime number using while loop

"""num=int(input("enter a number"))
i=2
while i <= num-1:
    if num%i==0:
        #print("not prime")
        break
    i+=1
if i==num:
    print("prime")
else:
    print("not prime")"""

#FOOR LOOP

'''str = "FAISALJ"
for char in str:
    print(str, end="  ")'''



"""str = "faisalj"
for char in str:
    if (char == 'a'):
        print("a found")
        break
    print(char)
else:
    print("end")"""
 
'''list=[3,5,7,9,2,4]
for num in list:
    print(num)'''


'''list=[32,34,54,98,45,23,12,98,76]
x=98
idx=0
for num in list:
    if (num==x):
        print(idx ,"=", num)
    
    idx+=1'''



#RANGE


'''a=range(1,20,2)
idx=len(a)
for i in a: 
    print(idx,"=",i)
    idx+=1'''

'''total=0
idx=0
for i in range(1,101):
    idx+=1
    total+=i
    print(total,"=",idx)'''

'''arr=[[2,5,3],[8,7,9],[1,7,3]]
for i in range(3):
    for j in range(3):
        print(f"{arr[i][j]:4}", end=' ')
    print()'''

'''a=[3,5,7,8,9,4]
for a in a:
    print(a)'''

'''for i in range(8):
    print('*'*(i))'''





'''a=int(8)
for i in range(1,a+1):
    print('3' * (i))'''

'''for i in range (8):
        print('o'* (i))

for i in range (8):
        print('*'*(8-i))'''

'''for i in range (8):
        print(' '*(8-i) + 'o' * i)
print()'''


'''for i in range (8):
    for j in range(8):
        print(' '*(8-i),(' '*(8-j)+'*'*j))'''

'''for i in range(8):
    print('*' *(8-i) + '' * (8-i) + '#' * ( i))'''

# "i" complet his own first loop with one "j" 
'''for i in range(1,8):
    for j in range(1,8):
        print(f"i{i},j{j}",end=' ')
    print()'''


'''for i in range(1,8):
    for j in range(1,i+1):
       print(i, end=' ')
    print()'''

#NESTED OF LOOP
'''def pattern():
    for i in range (1,8):
        for j in range(1,8):
            for k in range(1,8):
                print("*",end='          ')
        print()
pattern()'''

'''row=int(input("enter the number of row : "))
collum=int(input("enter the number of collum : "))
symbol=input("enter the symbol")
for i in range(row):
    for j in range(collum):
        print(symbol,end='')
    print()'''


#asice
'''char="!@#$%^&*()"
for i in char:
    print(i,"=",ord(i))'''

'''char="क"
for i in char:
    print(ord(i))'''


#QUESTION CREATED BY ME

"""a=int(input("enter the num"))
list=[]
i=1
x=24
idx=0
while i<=10:
    list.append(i*a)
    i+=1
for num in list:
    if (num==x):
        print(idx,"=",num)
    idx+=1"""
 

"""a=range(20)
for i in a:
    print(i)"""


"""for i in range (100,0,-1):
    print(i)"""


'''a=int(input("enter a number"))
for i in range(1,11):
    print(a*i)
    #pass
print("end")'''

#a=int(input("enter a number"))
'''a=7
i=1
sum=0
while i<=a:
    sum+=i
    i+=1
print(sum)'''

#tupple
"""tup=(45,76,89,33,55)
print(tup)
print(type(tup))
print(tup.count(45))"""

'''fruit=[1,3,5]
num=("ram","shayan", "mohan")
list=list(fruit)+list(num)
print(list)'''

#function
"""def table():
    n=int(input("enter the number"))
    i=1
    while i<11:
        print(n*i)
        i+=1 
table()"""

'''def evennumber():
    list=[8,3,6,7,8,9,7,6,4,6,5,3,1,3,4,5,7,9]
    even= [num for num  in list if num%2==0]
    return even
print(evennumber())'''

'''def sum(a,b):
    add=a+b
    print(add)
sum(6,8)'''
    

'''def pro(a=8,b=7):
    print(a*b)
    return a*b
pro()'''

print("_______________________________________________________")

'''def multiplication():
    a=int(input("entrr the vlue :"))
    b=int(input("enter the value :"))
    print(a*b)
    return(a*b)
multiplication()'''

'''from math import pi
def areacircle(r):
    area = pi*r**2
    print(area)
areacircle(6)'''

'''def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
greet("Bob")'''

'''def sum(a,b):
    print(a+b)
sum(5,6)
sum(7,8)
sum(9,10)'''


'''def char(name):
    print(f"hello, {name}!")
char("faisal")

#char("")'''

'''def call_fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)
call_fact(6)'''

'''def cal_inr(usd_value):
    inrvalue=usd_value*83
    print(usd_value,"USD = ",inrvalue)
cal_inr(7)
cal_inr(1)
cal_inr(100)'''


'''def call_fact(n):
    fact=5
    for i in range(1,11):
        table=fact*i
    print(table) '''



'''for i in range(1, 9):
    print(i, end=' ')
print()
for i in range(i):
    print("-", end=' ')'''

    

"""n=int(input("enter a number"))
i=1
sum=0
while i<=n:
    sum=sum+i
    i+=1
print(sum)"""


# def fibonacci(n):
#     fib_series = [0, 1]
#     while len(fib_series) < n:
#         fib_series.append(fib_series[-1] + fib_series[-2])
#     return fib_series

# Get the first 10 numbers in the Fibonacci series
#print(fibonacci(11))

# 2,4,6,8,10,12,14,16


# n = int(input("Enter the number: "))
# for i in range(1, n + 1):
#     if i % 2 == 0:
#         print(i, end=", ")
        
# n=int(input("enter the number :"))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i

# print(sum)



















































































"""def get_grade(marks):
    if marks >= 90:
        return 'A+'
    elif marks >= 80:
        return 'A'
    elif marks >= 70:
        return 'B'
    elif marks >= 60:
        return 'C'
    elif marks >= 50:
        return 'D'
    else:
        return 'F'

# Input and display grades for 100 students
for student_id in range(1, 101):
    while True:
        try:
            marks = int(input(f"Enter marks for Student {student_id} (0-100): "))
            if 0 <= marks <= 100:
                break
            else:
                print("Marks must be between 0 and 100. Please try again.")
        except ValueError:
            print("Invalid input. Please enter numeric marks.")

    grade = get_grade(marks)
    print(f"Student {student_id}: Marks = {marks}, Grade = {grade}")"""


#program by vinay
"""def check_eligibility(age):
    if age > 80:
        return "Cannot do anything due to old age."

    elif 40 <= age <= 60:
        return "Can fly."

    elif 18 <= age <= 30:
        return "Can drive."

    elif 5 <= age <= 15:
        return "Can run."

    else:
        return "Not eligible for any activity."

# Test the function
ages = [4, 10, 17, 25, 45, 65, 85]
for age in ages:
    print(f"Age: {age}, Eligibility: {check_eligibility(age)}")"""



#by vinay sir in class 2dec2024
"""arr=[1,2,3,],[4,5,6],[7,8,9]
print("2 D array ELEMENT")
print("-"*30)
print("non diognal elements")
print("-"*30)
s=0
p=1.0
f=0
for i in range(3):
    for j in range (3):
        if ((i!=j))and (i+j)!=(3-1):
            if (f==0):
                small=arr[i][j]
                big=arr[i][j]
                f=1
            print(f"{arr[i][j]:8}",end='')
            s=s+arr[i][j]
            p=p*arr[i][j]
            if (small>arr[i][j]):
                small=arr[i][j]
                big=arr[i][j]
        else:
            print(" "*8, end=' ')
    print()
    avg=s/3.0
print("-"*30) 
print("sum         :" ,s)
print("pro         :" ,p)
print(f"{'avrage      :'} {avg:<10.2}")
print("small       :" ,small)
print("big         :" ,big)"""
















#expriment
"""numbers=[]
numbers.append(input("1st no."))
numbers.append(input("2nd no."))
numbers.append(input("3rd no."))
numbers.append(input("4th no."))
numbers.append(input("5th no."))

even_sum=0
odd_count=0
i=0
while i<len(numbers):
    if numbers[i] % 2 == 0:
        even_sum += numbers[i]
    else:
        odd_count+=1
    i+=1      
print("sun of even : " , even_sum )
print("count of odd : " , odd_count)"""






'''i=1
while i<=10:
    print(5*i)
    i+=1'''



'''i=1
for i in range(1,12,2):
    print(5*i)
    i+=1'''

# HOLLOW SQUARE
'''n=5
for i  in range(1,n):
    for j in range(1,n):
        if i==1 or i==n-1 or j==1 or j==n-1:
            print("*", end=' ')
        else:
            print(" " , end = ' ')
    print()'''


# V I
"""num1=int(input("enter the 1st number :"))
num2=int(input("entre the 2nd number :"))
hyp=(num2+1-num1)*4
print('-'*hyp)
for i in range(1, 11):
    for j in range(num1, num2+1):
        result = f"{i * j:3}"
        print(result, end=' ')
        
    print()"""

