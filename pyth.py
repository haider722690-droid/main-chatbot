'''#Q1. A weather station records the temperature of a location. 
tem=int(input("Enter your temperature:"))
 
if tem < 0:
    print("Freezing weather")
elif tem > 0 and tem < 15:
    print("Cold")
elif tem > 16 and tem < 30:
    print("Normal")
elif tem > 31 and tem < 40:
    print("Hot")
elif tem > 41:
    print("Very Hot weather")
    
#Q2. You are designing an ATM transaction system. 
balance = 5000
withdrawal_amount = 1800
correct_pin = 1234
pin_attempts = 0

# Maximum 3 PIN attempts
while pin_attempts < 3:
    pin = int(input("Enter your PIN: "))

    if pin == correct_pin:
        print("PIN Verified!")

        # Check withdrawal amount
        if withdrawal_amount <= 0:
            print("Invalid Amount")

        elif withdrawal_amount % 100 != 0:
            print("Invalid Denomination")

        elif withdrawal_amount > balance:
            print("Insufficient Balance")

        else:
            balance = balance - withdrawal_amount
            print("Withdrawal Successful")
            print("Remaining Balance:", balance)

        break

    else:
        pin_attempts += 1
        print("Incorrect PIN")

        if pin_attempts == 3:
            print("Account Blocked. Maximum attempts reached.")

#Q3. An electricity company calculates the bill using slabs:
units = 250
bill = 0

if units <= 100:
    bill = units * 5

elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)

elif units <= 300:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

else:
    bill = (100 * 5) + (100 * 7) + (100 * 10) + ((units - 300) * 12)

print("Bill = ₹", bill)

if bill > 3000:
    print("High Consumption")

elif bill >= 1000:
    print("Moderate Consumption")

else:
    print("Low Consumption")
    
#Q4. A teacher enters marks for N students.   
n = int(input("Enter number of students: "))

passed = 0
failed = 0
invalid = 0

for i in range(n):
    marks = int(input("Enter marks: "))

    if marks < 0 or marks > 100:
        print("Invalid")
        invalid += 1

    elif marks >= 90:
        print("A")
        passed += 1

    elif marks >= 80:
        print("B")
        passed += 1

    elif marks >= 70:
        print("C")
        passed += 1

    elif marks >= 40:
        print("D")
        passed += 1

    else:
        print("Fail")
        failed += 1

print("Passed:", passed)
print("Failed:", failed)
print("Invalid:", invalid)

#Q5. A traffic monitoring system records the speed of N vehicles.
n = int(input("Enter number of vehicles: "))

total_fine = 0

for i in range(n):
    speed = int(input("Enter speed: "))

    if speed <= 60:
        print("Safe")

    elif speed <= 80:
        print("Warning")

    elif speed <= 100:
        print("Fine ₹1000")
        total_fine += 1000

    else:
        print("Fine ₹2000")
        total_fine += 2000

print("Total Fine: ₹", total_fine)

#Q6. Create a PIN verification system.
correct_pin = 2468
attempts = 0

while attempts < 3:
    pin = int(input("Enter PIN: "))

    if pin == correct_pin:
        print("Access Granted")
        break

    else:
        attempts += 1
        print("Incorrect PIN")

        if attempts == 3:
            print("Card Blocked")'''
            

'''numbers = range(1, 11)

even_numbers = [n*2 for n in numbers if n % 2 == 0]

print(even_numbers)'''

'''nubers = range(1, 11)
 
div_3 = [n for n in nubers if n % 3 == 0]

print(div_3)'''


'''celsius = float(input("Enter a temperature in celsius:"))

fahrenheit = (celsius * 9/5) + 32

print(fahrenheit)'''


'''words = ["haider", "sayyed", "umer","Shaikh","java","c","javascript"]

long_words = [word for word in words if len(word) > 4]

print(long_words)'''


'''num = [30 , 20 , 50 , 60 , 80 , 5 , 39 , 40]

extr=[n for n in num if n>40]
print(extr)'''

'''num= range(1,35)

prblm= [n*2 if n % 2 == 0 for n in num ]

print(prblm)'''

'''numbers = range(1,14)

result = ["Even" if n%2 == 0 else "Odd" for n in numbers]

print(result)'''

'''matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for x in matrix :
    for item in x:
        print(item)'''
'''#Given a list of integers, find the second largest unique element. If a second
#largest element does not exist, return -1 
num=[10,5,8,9,3,8]

larg=None
second = None

for i in num:
    if larg is None or i > larg:
        second = larg
        larg = i
    elif i != larg and (second is None or i > second):
        second = i'''
        
        
'''text= input("Enter your text:")
key=input("Enter your key:")

encrypt_text = text[::2] + text[1::2] 

print("Plain Text:", text)
print("Encrypted Text:", encrypt_text)'''

'''
#PDF-1
#Q1:-Basic Tuple Operations
#1. Create a tuple with at least 5 elements. 
tpl=(10, 20, 30, 40, 50)
#2. Access and print the first, third, and last elements of the tuple.
print("First element",tpl[0])
print("Third element",tpl[2])
print("Last element",tpl[-1])
#3. Print the length of the tuple.
print("Length of the tuple:", len(tpl))
#4. Check if a specific element exists in the tuple.

if 30 in tpl:
    print("Element exists")
else:   
    print("Element does not exist")
    
    
#Q2. Tuple Manipulation 
#11. Creates two tuples, t1 = (1, 2, 3) and t2 = (4, 5, 6).
t1=(1,2,3)
t2=(4,5,6)
#2. Concatenates them into a new tuple. 
t3=t1+t2
print("Concatenated tuple:",t3)
#3. Repeats the concatenated tuple twice.
t4=t3*2
print("Repeated tuple:",t4)
#4. Prints the final tuple. 
print("Final tuple:",t4)


#Q3. Count and Index Methods
#1. Creates a tuple with repeated elements. 
tpll=(1,2,3,2,4,2,5,2,6,2,7,2,8,2,9,2,10)
#2. Finds and prints the count of a specific element. 
print("Count of 2:",tpll.count(2))
#3. Finds the index of the first occurrence of a specific element.
print("First index of 2:",tpll.index(2))


#Q5. Tuple Sorting
#1. Takes a tuple of integers as input. 
t=tuple(map(int, input("Enter integers separated by spaces: ").split()))
#2. Converts it into a list. 
l=list(t)
#3. Sorts the list in ascending order. 
l.sort()
#4. Converts it back to a tuple and prints the result.
t_sorted = tuple(l)
print("Sorted tuple:", t_sorted)



#PDF-2
#1. Given a tuple containing the temperatures recorded during a week:

print("---------Temperature Analysis-----------")
temperatures = (32, 35, 29, 40, 38, 27, 31)
hot = 0
normal = 0
cold = 0

for temp in temperatures:
    if temp >= 35:
        hot += 1
    elif temp >= 30 or temp < 34:
        normal += 1
    else:
        cold += 1
        
print("Hot days:", hot)
print("Normal days:", normal)
print("Cold days:", cold)



#2. You are given a tuple containing marks of students:
print("---------Marks Analysis-----------") 
marks = (85, 42, 67, 29, 91, 55, 38, 76) 
distinction = 0
first_class = 0
passed = 0
failed = 0

for mark in marks:
    if mark >= 75:
        distinction += 1
    elif mark >= 60:
        first_class += 1    
    elif mark >= 40:
        passed += 1
    else:
        failed += 1
        
print("Distinction:", distinction)
print("First Class:", first_class)
print("Passed:", passed)
print("Failed:", failed)



#3. You are given a tuple containing the scores of players in a tournament:
print("---------Tournament Scores Analysis-----------")
scores = (45, 82, 67, 91, 38, 76, 54, 99, 61, 29, 88, 73)
scores = (45, 82, 67, 91, 38, 76, 54, 99, 61, 29, 88, 73)

excellent = 0
very_good = 0
good = 0
average_category = 0
poor = 0

# Category counting
for score in scores:

    if score >= 90:
        excellent += 1

    elif score >= 75:
        very_good += 1

    elif score >= 50:
        good += 1

    elif score >= 30:
        average_category += 1

    else:
        poor += 1


# Find highest and lowest without max() or min()
highest = scores[0]
lowest = scores[0]

for score in scores:

    if score > highest:
        highest = score

    if score < lowest:
        lowest = score


# Calculate average
total = 0

for score in scores:
    total += score

average = total / len(scores)


# Count scores above average
above_average = 0

for score in scores:
    if score > average:
        above_average += 1


# Print complete analysis
print("Excellent:", excellent)
print("Very Good:", very_good)
print("Good:", good)
print("Average:", average_category)
print("Poor:", poor)

print("Highest Score:", highest)
print("Lowest Score:", lowest)

print("Average Score:", average)
print("Above Average:", above_average)



def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))'''
'''
def master_func(a,b,*args,**kwargs):
    print(f"a:{a}")
    print(f"b:{b}")
    print(f"args:{args}")
    print(f"kwargs:{kwargs}")

master_func(1,2,3,4,5,name="haider",age=20)'''

'''def introduce(name,age,city):
    print(f"My name is {name}. I am {age} years old and I live in {city}.")
    
user_list=["alice","20","london",]
introduce(*user_list)  # Unpacking the list into function arguments
    
user_dict={"name":"bob","age":"30","city":"paris"}
introduce(**user_dict)


multiply = lambda x,y:x*y
print(multiply(5,6))


checks = lambda x:"Positive" if x>0 else "Negative" if x<0 else "Zero"
print(checks(10))
print(checks(-5))
print(checks(0))

num=[1,2,3,4,5]
sq=list(map(lambda x:x**2,num))
print(sq)

numb=[12,7,8,9,15,18]
even=list(filter(lambda x:x%2==0,numb))
print(even)

studs=[("haider",20),("shaikh",18),("umer",18),("zeba",23)]
result=sorted(studs, key=lambda stud:stud[1])
print(result)

studns=[("haider",20),("shaikh",18),("umer",18),("zeba",23)]
result=max(studns, key=lambda stud:stud[1])
print(result)

prices=[1000,1500,3000,1200]
dis_price=list(map(lambda x:x*0.9,prices))
print(dis_price)

emp=[("haider",50000),("shaikh",60000),("umer",55000),("zeba",70000)]
high=list(filter(lambda emp:emp[1]>55000,emp))
print(high)


products=[{"name":"laptop","price":1000},{"name":"phone","price":500},{"name":"tablet","price":800}]
products_sorted=sorted(products, key=lambda product:product["price"])
print(products_sorted)'''

'''marks=[{"name":"haider","marks":85},{"name":"shaikh","marks":75},{"name":"umer","marks":90},{"name":"zeba","marks":65}]
results=list(map(lambda mark :"Pass" if marks[1].value>=40 else "Fail",marks))
print(results)'''


lts=[2,5,8,11,14,7]
def count_even_odd(lts):
    even_count = 0
    odd_count = 0
    
    for num in lts:
        if num % 2 == 0:
            even_count +=1
        else:
            odd_count +=1
    
    return (even_count, odd_count)

result = count_even_odd(lts)
print(result)

def update_stock(inventory, sales):
    for product, quantity_sold in sales:
        if product in inventory:  # check if product exists
            if inventory[product] >= quantity_sold:  # enough stock available
                inventory[product] -= quantity_sold
            # if not enough stock, do nothing
    return inventory



inventory = {
    "Pen": 15,
    "Book": 12,
    "Pencil": 10
}

sales = [
    ("Pen", 3),
    ("Book", 2),
    ("Pencil", 2),
    
]

updated_inventory = update_stock(inventory, sales)
print(updated_inventory)


def find_duplicate_transactions(transactions):
    seen = {}          # dictionary to track transaction_id → list of amounts
    duplicates = []    # list to store duplicate transaction IDs
    
    for txn_id, amount in transactions:
        if txn_id not in seen:
            seen[txn_id] = [amount]   # first time → store amount
        else:
            if amount in seen[txn_id]:   # same amount already recorded
                if txn_id not in duplicates:   # ensure only once in result
                    duplicates.append(txn_id)
            else:
                seen[txn_id].append(amount)   # new amount for same ID
    
    return duplicates


# Example usage:
transactions = [
    ("T101", 500),
    ("T102", 300),
    ("T101", 500),
    ("T103", 700),
    ("T102", 400),
    ("T102", 300),
    ("T104", 200)
]

print(find_duplicate_transactions(transactions))

def analyze_students(students):
    # 1. Calculate class average
    total_marks = 0
    for _, marks in students:
        total_marks += marks
    class_average = total_marks / len(students)
    
    # 2. Find students scoring above average
    above_avg = []
    for name, marks in students:
        if marks > class_average:
            above_avg.append((name, marks))
    
    # 3. Sort by marks (descending), then by name (alphabetical)
    above_avg_sorted = sorted(above_avg, key=lambda x: (-x[1], x[0]))
    
    # 4. Return dictionary
    return {
        'class_average': class_average,
        'above_average': above_avg_sorted
    }


# Example usage:
students = [
    ("Amit", 75),
    ("Neha", 90),
    ("Raj", 60),
    ("Priya", 85),
    ("Sam", 90)
]

result = analyze_students(students)
print(result)




