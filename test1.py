
import os
from tabnanny import check
from numpy import long
import psutil
import pandas as pd



header = "userid,username,country"
print(header)

usernames = ["batman", "superman", "ironman", "hulk", "deadpool", "thor"]
email_domains = [
    "@gmail.com", "@gmail.in", "@yahoo.com", "@yahoo.in", "@hotmail.com",
    "@outlook.com", "@live.com", "@rediffmail.com", "@protonmail.com",
    "@icloud.com", "@aol.com", "@msn.com", "@zoho.com", "@mail.com", "@gmx.com"
]

countries = ["india", "China", "USA","Russia","Germany"]

user_id = 1

for name in usernames:
    for country in countries:
        for domain in email_domains:
            email = name + domain if name else ""
            print(f"{user_id},{email},{country.upper()}")
            user_id += 1


process = psutil.Process(os.getpid())
print(f"Memory used: {process.memory_info().rss / 1024 ** 2:.2f} MB")


a="ro"

usr=(a,"ll",123,123)

print(usr)

for i in usr:
    print (i)

usr=[a,"ll",123,123]

print(usr)


for i in usr:
    print (i)

usr={a,"ll",123,123}

print(usr)


for i in usr:
    print (i)

usr={1:"rohan",2:"deadpool"}

print(usr)


for i,k in usr.items():
    print (i,k)
    
def names(var):
    return "hi "+var
   
msg=names("Rohan")

print(msg)



def namesprint(var):
    print("HI : " + var)
    

namesprint("deadpool")

del usr
del usernames


process = psutil.Process(os.getpid())
print(f"Memory used: {process.memory_info().rss / 1024 ** 2:.2f} MB")


gg = (('peter parker','spider-man',17),('tony stark','iron man',30),('bruce banner','hulk',33))

def printsome(var):
    print(type(var))
    for i,j,k in var:
        print(i + " is " + j)
        if k > 21:
            print(j + " is an adult.")
        else:
            pass
    
    
    
printsome(gg)
 
def printsomeadult(var):
    a=0
    for i,j,k in var:
        if k > 21:
            a+=1
    return a
 
 
msg = printsomeadult(gg)

print(f"Number of adults : ", msg)


df = pd.read_csv(r"C:\Users\Admin\Desktop\pyspark\pyspark_data\Electric_Vehicle_Population_Data.csv")
print(df)

print ("++++++++++++++++++++++")

print(df.head())

df.info()

df.describe()


print(df[df['State'] != 'WA'])

print(df.loc[df['State'].notna() & (df['State'] != ''), 'State'].unique())

print(len(df))



gg = (('peter parker','spider-man',17),('tony stark','iron man',30),('bruce banner','hulk',33))

def details(*details):
    for detail in details:
        print(f"Name: {detail[0]}, Alias: {detail[1]}, Age: {detail[2]}")
        if detail[2] > 21:
            print(f"{detail[1]} is an adult.")
        else:
            print(f"{detail[1]} is not an adult.")

details(*gg)

def checkduplicate(listing):
    if len(listing) == len(set(listing)):
        print("No duplicates found.")
    else:
        print("Duplicates found.")
        duplicates = set(x for x in listing if listing.count(x) > 1)
        print(f"Duplicate values: {duplicates}")

checking = [1,2,3,4,4,4,45,6,7,8,9,1,10]
checkduplicate(checking)


s= "hello world"
s = list(s.split(" "))
s.reverse()
s = " ".join(s)
print(s)

lambda_func = lambda s: s[0].upper()

print(lambda_func("hello world"))

arr = [[11, 2, 4], [4, 5, 6], [10, 8, -15]]

def diagonalDifference(arr):
    left_diagonal = sum(arr[i][i] for i in range(len(arr)))
    right_diagonal = sum(arr[i][len(arr) - 1 - i] for i in range(len(arr)))
    return abs(left_diagonal - right_diagonal)

gg = diagonalDifference(arr)

print(gg)


def plusMinus(arr):
    # Write your code here
    pos = sum(1 for i in arr if i > 0)
    neg = sum(1 for i in arr if i < 0)
    zero = sum(1 for i in arr if i == 0)
    total = len(arr)
    print(f"{pos/total:.6f}")
    print(f"{neg/total:.6f}")
    print(f"{zero/total:.6f}")

plusMinus([-4, 3, -9, 0, 4, 1])

def printstairs(n):
    for i in range(n):
        j=n-i-1
        k=n-j
        print(j,k)
        print(j*" " + "#"*k)

printstairs(6)


def printminmax(n):
    n.sort()
    min=0
    max=0
    for i in n[0:4]:
        min=min+i

    for i in n[-4:]:
        max=max+i

    print(min,max)


gg=[1,6,3,4,5]

printminmax(gg)

def printmaxnum(n):
    n.sort()
    print(n.count(n[-1]))


printmaxnum(gg)

from datetime import datetime

tt='07:05:45PM'

def convertto24(n):
    gg=datetime.strptime(tt,"%I:%M:%S%p").strftime("%H:%M:%S")
    print(gg)

convertto24(tt)

def checkpangram(n):
    gg = n.lower()
    print(gg)

    letters = set(ch for ch in gg if ch.isalpha())

    if len(letters) == 26:
        return "pangram"
    else :
        return "not pangram"

aa = checkpangram("The quick brown fox jumps over the lazy dog")
print(aa)


gg_grades = [73,67,38,33]

def gradingStudents(grades):
    gg=[]
    rounded=0
    for i in grades:
        rounded=(5 * round(i / 5))
        if (rounded - i) < 3 & rounded > 40: 
            gg.append(rounded)
        else:
            gg.append(i)

    print(gg)

        
gradingStudents(gg_grades)


import string
from itertools import groupby

def weightedUniformStrings(s, queries):
    result = []
    letter_weights = {ch: i for i, ch in enumerate(string.ascii_lowercase, start=1)}
    
    weights = set()   # use set for fast lookup
    
    for char, group in groupby(s):
        length = len(list(group))   # how many times the char repeats consecutively
        for i in range(1, length + 1):
            weights.add(letter_weights[char] * i)
    
    # Check queries
    for q in queries:
        result.append("YES" if q in weights else "NO")
    
    return result



gg=weightedUniformStrings("aaafff",[1,2,3,6,12,22])

print(gg)


class Dog():

    def __init__(self,name,age):
        self.name = name
        self.age = age
    


gg = Dog("tommy","11")

print("my name is " + gg.name + " and age is " + gg.age)


def countApplesAndOranges(s, t, a, b, apples, oranges):
    count_a=0
    count_o=0
    for i in apples:
        final_place_a = i + a
        if s <= final_place_a <= t:
            count_a=count_a+1
    

    for j in oranges:
        final_place_o = j + b
        if s <= final_place_o <= t:
            count_o=count_o+1

    print(count_a)
    print(count_o)


countApplesAndOranges(7,11,5,15,[-2,2,1],[5,-6])


def aadad