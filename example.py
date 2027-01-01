# a = 20
# b = 3

# print(f"{a} dividedd by {b} is {a / b}")

# print("Welcome to the tax calculator")
# price = float(input("Enter the price: "))
# tax = float(input("enter the tax:  "))
# total = price * tax

# print(f"price: {price:.2f}")
# print(f"tax: {tax:.2f}")
# print(f"total: {total:.2f}")    


# name = "shanmukha"
# score = 100

# print(f"{'name':<15}: {name:>15}")
# print(f"{'score':<15}: {score:>15}")
# print(f"{'Status':<15}: ⁴{'Active':>15}")

# first = "one\t"
# last = "two\t"

# full = first + last
# print(full *10)


# import string

# print("enter your age")
# age =string(input("your age : "))

# print(age)

# age = 25
# print("age: " + str(25))

# print("ha" *50)

# case converssion method

#text = "shanmukha is belive our ownself"
# print(text)
# print(text.upper())
# print(text.lower())
# print(text.title())
# print(text.capitalize())

#taken username from the user, upper case or lower case can we convert in the backend
# username = input("Enter your name:  ")
# username = username.strip()
# username = username.lower()
# print(username)
# username = username.upper()
# username = username.strip()
# print(username)
# print(len(username))

# if else how its work 

# if "Hello":
#     print("good")
# if None:
#    print("never")
# if [1, 2, 3]:
#      print("has items")

#simple example for voting method    
# text = str(input("hii what is your name:   "))

# age = int(input("Enter your age: "))

# if age >= 18:
#     print(text, "u can vote")
# else:
#     print(text, "sorry u r under age")

#binary to decimal conversion
# print(bin(-1))

# print(ord("A"))
# print(bin((ord("A"))))
# print(round(0.1 + 0.2, 10))

# a = 10
# b = "shanmukha"
# c = 0.1

# print(type(a))
# print(type(b))
# print(type(c))

# big = 10 * 100
# print(big)
# print(type(big))
# population = 80_000_000_0
# print(population)

# price =99.99
# temp = -3.5
# print(type(price))

# p = 0.1 + 0.2 

# print(round(p, 16))

# print(10 / 3)
# print(10 // 3)
# print(10 % 8)

# print(-7 / 2)

#logical operators(using and, or, not)

# age = 25
# has_id = False

# print(age >=18 and has_id)
# print(age >=18 )
# print(age >=26 or age >=26 and has_id)
# print(age >=18 and not has_id)

# print(bool(input("Enter your name:   ") or input("Enter your name:   ")))

# print(bool({}))
# print(bool([]))
# print(bool(()))
# print(bool(set()))
# print(bool(None))
# print(bool(""))
# print(bool(0)) 
# print(bool(0.0))    
# print(bool(0j)) 
# print(bool(False))
# print(bool(range(0)))

# name = input("Enter your name:  ")
# getting = name or "anonymous"
# print(f"Hello {getting}")

# name = input("Enter your name:  ")
# age = int(input("Enter your age:  "))
# name1 = input("Enter your name:  ")

# print(f"i am {name} and i love you soo {name1} and my age is {age}")

# result = "yes"
# yes = "NO"
# print(type(result))
# print(bool(result))
# print(result is yes)

# print("p" in "python")
# print("java" in "python")
# print("p" not in "python")
# print("java" not in "python")

# print( (3 + 5) * 3)
# print( 10 == 10)
# print( 5 != 10)
# print( 10 > 10)
# print( 10 < 10) 
# print( 10 >= 10)
# print( 10 <= 10)

# print(10 == 10)
# print("shannu" is "alita")

# if False:
#     print("i am good")
#     print("i am fine")
# print("i am not good")

# result calculator
# score = int(input("Enter your score:  "))

# if score >= 90:
#     print(f"your score is {score} and your grade is A")
# elif score >= 80:
#     print(f"your score is {score} and your grade is B")
# elif score >= 70:
#     print(f"your score is {score} and your grade is C")
# elif score >= 60:
#     print(f"your score is {score} and your grade is D") 
# else:
#     print(f"your score is : {score} , you are fail")

#nested if condition

# age = int(input("enter your age:  "))
# if age >= 18:
#    print("you are go to next cheking process")

#    has_id = input("do u have an id card (yes/no):  ")
#    if has_id == "yes":
#         print("you can go to office")
#    else:
#       print("you are not allowed")

# else:
#    print("you are under age")

# age = 18
# has_id = True
# if age >= 18 and has_id:
#     print("u can go")


#login
# username = input("Enter your username: ")

# if not username:
#     print("Username can't be empty")

# elif username == "admin":
#     print("Unknown user")

# else:
#     password = input("Enter your password: ")

#     if not password:
#         print("Password can't be empty")
#     else:
#         print("Login successful")

# username = input("Enter your username: ")
# password = input("Enter your password: ")

# if not username:
#     print("Username can't be empty")
# elif not password:
#     print("Password can't be empty")
# elif username != "admin":
#     print("Unknown user")
# elif password != "password123":
#     print("Incorrect password")
# else:
#     print("Login successful")

# ATM withdrawal

# balance = 1000
# pin = input("Enter your PIN: ")
# if pin != "1234":
#     print("Incorrect PIN")
# else:
#     amount = float(input("Enter the amount to withdraw: "))
#     if amount <= 0:
#         print("Invalid amount")
#     elif amount > balance:
#         print("Insufficient funds")
#     else:
#         balance -= amount
#         print(f"Withdrawal successful. New balance: {balance:.2f}")




# age = 18
# if age >= 18:
#     pass
# else:
#     print("You are underage")


# name = input("Enter your name: ")
# name = "shannu"
# from os import name

# name = "shannu"
# if name:
#     print(f"Hello {name}")

# if name != "shannu":
#     print(f"Hello {name}")
# else:
#     print("sorry shannu")

# turnary operator
# age =25
# status = "adult" if age >=18 else "minor" 
# print(status)

# x = int(input("enter no:  "))
# result = "even" if x % 2 == 0 else "odd"
# print(result)


#while loop
# count = 0
# while count <5:
#     print(count)
#     count += 1

# match(switch case)
# command = input("enter the command:  ")

# match command:
#     case "start":
#         print("starting....")
#     case "stop":
#         print("stoping...")
#     case "restart":
#         print("restarting...")
#     case _:
#         print("unknown command")


# day = input("Enter day: ")

# match day:
#     case "sunday" | "saturday":
#         print("weekend")

#     case "monday" | "tuesday" | "thursday":
#         print("week days")

# age = int(input("enter your age:  "))
# match age:
#     case n if n < 18:
#         print("under age")
#     case n if n >= 18:
#         print("adult")


#while loop

# count = 0
# while count <=5:
#     print(count)
#     count += 1
# print("done")

# i = 0
# while i < 5:
#     print(i)
#     i +=1

# for i in range(5):
#     print(i)

# user_input = input("command:  ")

# while user_input != "quit":
#     print (f"processing: {user_input}")
#     user_input = input("command: ")

# while True:
#     command = input(" Enter the command (quit or exit): ").strip().lower()
#     if command =="quit":
#         print("Good bye!")
#         break
#     print(f"you are enterd: {command}")

count = 0
# while count < 100:
#     if count == 5:
#         print(" Reached 5 stopping erly")
#         break
#     print(count)
#     count +=1

# count = 0
# while count < 15:
#     count += 1
#     if count % 2 == 0:
#         continue
#     print(count)

# count = 0
# while count <10:
#     count +=1
#     if count %2 == 0:
#         continue
#     print(count)

# while True:
#     user_input = input("enter a number:  (or 'done' to finish):  ").lower().strip()
#     if user_input.lower() == "done":
#         break
     
#     if not user_input.isdigit():
#         print("enter a vaild number")
#         continue


#     number = int(user_input)
#     print(number)
# print("png finsh")

# target = 120
# guess = 0
# while guess < 5:
#     attempt = int(input("gess the number:  "))
#     guess +=1
#     if attempt == target:
#         print("ur right")
#         break

# else:
#     print("ur out of attempt")

# using for loop
# for i in range(5):
#     print(i)

# for i in iter(int, 1):
#     line = (input("enter somthing (done or quit): "))
#     if line == "quit":
#         print(f"ur are entred:  {line}")
#         break

# for i in range(0, 15, 2):
#     print(i)

# for i in range(15, 0, -1):
#     print(i)

# for char in ("python"):
#     print(char)

# text = "python"
# for i in range(len(text)):
#     print(i, text[i])

# text = input("Enter a sentence: ")

# vowel_count = 0
# consonant_count = 0

# for char in text.lower():
#     if char in "aeiou":
#         vowel_count += 1
#     elif char.isalpha():
#         consonant_count += 1

# print(f"Vowels: {vowel_count}")
# print(f"Consonants: {consonant_count}")

# count = 0
# for i in range(10):
#     if i == 5:
#         print("found 5 ")
#         break
#     print(i)


# for i in range(10):
#     if i % 3 == 0:
#         continue
#     print(i)

# target ="p"
# text = "python"

# for char in text:
#     if char == target:
#         print(f"found {target} in {text}")
#         break

# else:
#     print(f" {target} not found {text}")

# for i in range(1, 4):
#     for j in range(1, 11):
#         print(f"{i} x {j} = {i * j} ")
#     print("="  * 10)


# for i in range(1, 10):
#     print("*" * i)

# today we can practice list data types(03/09/2026)

# name = ["shannu", "kaveri", "paapu"]
# vegitables = ["tomoto", "onion", "patato"]
# D_mart =["rice", "dal", "sugar"]
# mixed = [143, "muddumma", 143.2, True]
# print(name)
# print(vegitables)
# print(D_mart)
# print(mixed)


# D_mart =["rice", "dal", "sugar"]
# for item in D_mart:
#     print(item)
# print(len(D_mart))

# aisle_num = list(range(1, 6))
# print(aisle_num)
# empty = []
# print(empty)
# d_mart = list("DMART")
# print(d_mart)

# vegitables = ["tomoto", "onion", "patato", "carrot", "beens"]
# first = vegitables[0]
# second = vegitables[1]
# last = vegitables[-1]
# second_last = vegitables[-2]
# print(f"this is the indexing \n {first}\n {second}\n {last}\n {second_last}")


# price = [10, 20, 30, 70, 80, 50]
# first = price[0:3]
# mid_range = price[2:5]
# avg = price[:5]
# mid_avg = price[::-2]

# print(f"slicing \n {first} \n {mid_range} \n {avg} \n {mid_avg} \n")

# list is mutable how to see 
# veg = ["tomoto", "onion", "patato", "carrot", "beens"]
# first = veg[2]
# print(first)
# veg[2] = "cabbage"

# print (veg)

#  share cart 
# my_cart = ["rice", "dal", "sugar"]
# wife_cart = my_cart
# wife_cart.append("solt")
# my_cart.append("ghee")
# print(my_cart)
# print(wife_cart)

# me and my friend cart
# my_cart = ["rice", "dal", "sugar"]
# frd_cart = my_cart.copy()
# frd_cart.append("apple")
# print(f"this is my cart = {my_cart} ")
# print(f"My friend cart ={frd_cart}")


# cart = ["rice", "dal", "ghee", "apple"]
# print(cart)
# cart.insert(0, "sugar")
# print(cart)

# cart.pop()
# print(cart)

# cart.remove("rice")
# print(cart)

# my_cart = ["rice", "dal", "ghee", "apple"]
# for cart in my_cart:
#     print(cart)
# print(my_cart)

# my_cart = ["rice", "dal", "ghee", "apple"]

# has = "dal" in my_cart
# print(has)

# has2 = "solt" in my_cart
# print(has2)

# has3 = "solt" not in my_cart
# print(has3)

# prices =[]
# for i  in range(3):
#     p =int(input(f"price {i+1}:  ₹ "))
#     print(prices)
#     prices.append(p)
# total = sum(prices)
# avg = total / len(prices)

# print(f"total : {total}")
# print(f"avg : {avg}")
# print(f"in the price list {prices}")

# cart = [
#     ["dal", "rice", "bele"],
#     ["oil", "ghee", "butter"],
#     ["soap", "shampoo","diterjent"],
# ]
# print (cart[0][2])
# print (cart[1][1])
# print (cart[2][1])

# my_cart = ["rice", "dal", "ghee", "apple"]    
# letters = list("Dmart")
# alise = list(range(1, 10))
# print(letters)
# print(alise)

#  check empty list
# cart = []
# if cart:
#     print(" has items")
# else:
#     print("has no items")

# cart.append("rice")
# cart.append("dal")
# if cart:
#     print(cart)
#     print(len(cart))
# else:
#     print("no items")

#  sum min max in a list
# prices = [10, 20, 40, 70, 30, 80, 55]
# low = sum(prices)
# mid = min(prices)
# avg = max(prices)

# print(f"to check {low}\n {mid}\n {avg}")
# print(len(prices))

# list in a loop
# max = []
# for p in prices:
#     if p > 50:
#         max.append(p)
# print(max)
# print(len(max))

# nested list
# veg = ["carrot", "beens", "onion"]
# fruts = ["apple","orange", "graps"]
# dinasi = ["dal", "rice", "oil"]

# cart = [veg, fruts, dinasi]
# print(cart)
# first = cart[0]
# print(first)
# sec = cart[1][1]
# print(sec)

# veg = ["carrot", "beens", "onion"]
# fruts = ["apple","orange", "graps"]
# dinasi = ["dal", "rice", "oil"]

# cart = [veg, fruts, dinasi]
# print(cart)
# first = cart[0]
# print(first)
# sec = cart[1][1]
# print(sec)


# today i have learn some concept
# Dunder method
# iterator 
# itaration
# genarative method
# chip manufacturing concept
# today i have learn some concept
# functions
# oops concept
# comparissions 
# loops in short cut way

#13/09/2026 list in advance
#empty list

# cart = []
# if cart:
#     print("list has items")
# else:
#     print("list is empty")

# cart.append("rice")
# if cart:
#     print("cart has item")
#     print(len(cart))

# cart = ["rice", "oil"]
# cart.append("dal")
# print(cart)

# cart.append(["apple", "banana"])
# print(cart)

# cart.extend(["car", "van"])
# print(cart)

# sort and sorted 

# num = [123, 34, 55, 60, 90, 75]
# num.sort()
# print(num)

# price = sorted(num)
# print(price)
# robot_position = (10, 20, 30)

# print(robot_position[0])
# print(robot_position[1])
# print(robot_position[2])

# detected_objects = {"person", "chair", "cup", "person"}

# print(detected_objects)

# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year

#     def start(self):
#         print(f"{self.brand} {self.model} is starting...")

#     def stop(self):
#         print(f"{self.brand} {self.model} is stopped.")

#     def display_info(self):
#         print("Brand:", self.brand)
#         print("Model:", self.model)
#         print("Year:", self.year)


# # Create object
# car1 = Car("Toyota", "Fortuner", 2025)

# # Access methods
# car1.display_info()
# car1.start()
# car1.stop()

# class Car:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.__speed = speed   # private variable

#     def show_speed(self):
#         print("Speed:", self.__speed)

#     def increase_speed(self, value):
#         self.__speed += value


# car1 = Car("Toyota", 100)

# car1.show_speed()

# car1.increase_speed(20)

# car1.show_speed()

# class Car:
#     def start(self):
#         print("Car is starting")

#     def stop(self):
#         print("Car is stopping")


# class BMW(Car):
#     def turbo(self):
#         print("BMW turbo is ON")


# car = BMW()

# car.start()      # inherited from Car
# car.stop()       # inherited from Car
# car.turbo()      # BMW's own method

# class Car:
#     def move(self):
#         print("Car is driving")


# class Bike:
#     def move(self):
#         print("Bike is riding")


# car = Car()
# bike = Bike()

# car.move()
# bike.move()
from abc import ABC, abstractmethod


class Car(ABC):

    @abstractmethod
    def start(self):
        pass


class BMW(Car):

    def start(self):
        print("BMW engine started")


class Tesla(Car):

    def start(self):
        print("Tesla motor started")


car1 = BMW()
car2 = Tesla()

car1.start()
car2.start()

numbers = [10, 20, 30, 40, 50]

print(numbers)
print(numbers[0])

numbers.append(60)
numbers.remove(30)

print(numbers)

numbers = [10, 20, 30, 40, 50]

target = 40

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index:", i)
        break
else:
    print("Not found")
     
stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

print("Removed:", stack.pop())

print(stack)

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


arr = [10, 20, 30, 40, 50]
print(binary_search(arr, 40))

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


print(bubble_sort([5, 2, 8, 1, 3]))

def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


print(selection_sort([5, 2, 8, 1, 3]))

from collections import deque

q = deque()

q.append(10)
q.append(20)
q.append(30)

print(q.popleft())  # 10

freq = {}

arr = [1, 2, 2, 3, 3, 3]

for x in arr:
    freq[x] = freq.get(x, 0) + 1

print(freq)

seen = set()

for x in [1, 2, 2, 3, 1]:
    if x in seen:
        print("Duplicate:", x)
    seen.add(x)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def display(self):
        curr = self.head

        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next

        print("None")

def inspect_materials():
    status = input("Are materials approved? (yes/no): ")

    if status.lower() == "yes":
        print("Materials approved.")
        return True
    else:
        print("Materials rejected.")
        return False
ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)



ll.display()


w = [10, 20, 30]
v = [60, 100, 120]
cap = 50
items = sorted(zip(w, v), key=lambda x: x[1]/x[0], reverse=True)
total = 0
for wt, val in items:
    if wt <= cap: total += val; cap -= wt
print("Value =", total)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load sales data
df = pd.read_csv("sales.csv")

# Inspect the data
print(df.head())
print(df.info())

# Clean the data
df = df.drop_duplicates()
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.dropna(subset=["Sales", "Date"])

# Calculate KPIs
total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
total_transactions = len(df)

print("Total Sales:", round(total_sales, 2))
print("Average Sales:", round(average_sales, 2))
print("Transactions:", total_transactions)

# Monthly sales trend
df["Month"] = df["Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()

print(monthly_sales)

# Visualize monthly sales
monthly_sales.index = monthly_sales.index.astype(str)
monthly_sales.plot(kind="line", marker="o", figsize=(10, 5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

import math

x1, y1 = 2, 3
x2, y2 = 5, 7

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print("Euclidean Distance:", distance)


x1, y1 = 2, 3
x2, y2 = 5, 7

distance = abs(x2 - x1) + abs(y2 - y1)

print("Manhattan Distance:", distance)

from geopy.distance import geodesic

point1 = (12.9716, 77.5946)  # Bengaluru
point2 = (13.0827, 80.2707)  # Chennai

distance = geodesic(point1, point2).km

print("Distance:", round(distance, 2), "km")

import serial
import time

# Connect to Arduino (change COM port as needed)
robot = serial.Serial("COM3", 9600, timeout=2)
time.sleep(2)

while True:
    try:
        data = robot.readline().decode().strip()

        if data:
            distance = float(data)

            if 2 <= distance <= 400:
                print("Sensor Working - Distance:", distance, "cm")
            else:
                print("Sensor Reading Out of Range")

        else:
            print("No Sensor Data - Check Connection")

    except ValueError:
        print("Invalid Sensor Data")

    except KeyboardInterrupt:
        print("Robot Sensor Test Stopped")
        break

    except serial.SerialException:
        print("Serial Connection Error")
        break




import nxt
from nxt.sensor import Touch

try:
    with nxt.locator.find() as brick:
        print("NXT Robot Connected Successfully!")

        sensor = Touch(brick, nxt.sensor.Port.S1)

        print("Testing touch sensor... Press and release it.")

        while True:
            print("Touch sensor value:", sensor.is_pressed())

except KeyboardInterrupt:
    print("\nSensor test stopped.")

except Exception as e:
    print("Connection or sensor error:", e)



from ultralytics import YOLO

# Load a pretrained YOLO model
model = YOLO("yolov8n.pt")

# Train it to detect the four robot classes
model.train(
    data="robot_dataset/robot.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    project="robot_detection",
    name="robot_model"
)

print("Training completed!")

from ultralytics import YOLO

model = YOLO(
    "robot_detection/robot_model/weights/best.pt"
)

model.predict(
    source=0,
    show=True,
    conf=0.40
)



from ultralytics import YOLO
import cv2

# Load the trained NXT robot detection model
model = YOLO("best.pt")

# Four types of NXT robots
robot_types = [
    "Line_Follower",
    "Obstacle_Avoider",
    "Robotic_Arm",
    "Mobile_Robot"
]

# Load input image
image = cv2.imread("nxt_robot.jpg")

if image is None:
    raise FileNotFoundError("Image not found: nxt_robot.jpg")

# Detect robots
results = model.predict(image, conf=0.40)

for result in results:
    for box in result.boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        x1, y1, x2, y2 = map(
            int, box.xyxy[0].tolist()
        )

        if class_id < len(robot_types):
            name = robot_types[class_id]
        else:
            name = f"Class_{class_id}"

        # Draw bounding box
        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        # Add label
        label = f"{name}: {confidence:.2f}"
        cv2.putText(
            image,
            label,
            (x1, max(y1 - 10, 20)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

        print(f"Detected: {name}, Confidence: {confidence:.2%}")

# Display result
cv2.imshow("NXT Robot Detection", image)
cv2.imwrite("nxt_detection_result.jpg", image)
cv2.waitKey(0)
cv2.destroyAllWindows()


import time

def move_robot_arm(robot_type, x, y, z):
    print(f"\nRobot type: {robot_type}")
    print(f"Moving to X={x}, Y={y}, Z={z}")
    time.sleep(1)
    print("Movement completed!")

# 1. Cartesian robot
move_robot_arm("Cartesian", 10, 20, 30)

# 2. SCARA robot
move_robot_arm("SCARA", 15, 10, 5)

# 3. Articulated robot
move_robot_arm("Articulated", 20, 15, 10)

# 4. Cylindrical robot
move_robot_arm("Cylindrical", 10, 10, 25)

from nxt.locator import find_one
from nxt.motor import Motor, PORT_A, PORT_B, PORT_C

brick = find_one()

base = Motor(brick, PORT_A)
shoulder = Motor(brick, PORT_B)
gripper = Motor(brick, PORT_C)

# 1. Rotate the base
base.turn(50, 90)

# 2. Raise the arm
shoulder.turn(50, 90)

# 3. Close the gripper
gripper.turn(30, 45)

# 4. Return the arm
shoulder.turn(50, -90)
base.turn(50, -90)

print("Robot arm sequence completed")

from nxt.locator import find_one
from nxt.motor import Motor, PORT_A, PORT_B, PORT_C

brick = find_one()

base = Motor(brick, PORT_A)
arm = Motor(brick, PORT_B)
claw = Motor(brick, PORT_C)

# Step 1: Open the claw
claw.turn(30, -45)

# Step 2: Lower the arm
arm.turn(40, -60)

# Step 3: Grab the object
claw.turn(30, 45)

# Step 4: Lift the object
arm.turn(40, 60)

# Step 5: Rotate the base
base.turn(40, 90)

# Step 6: Release the object
claw.turn(30, -45)

print("Pick and place completed!")

distance = get_distance()
if distance <= 30.48:
    print("Obstacle detected - Stop Robot")
    stop()
else:
    print("No object - Move Forward")
    forward()

while True:
    distance = get_distance()
    if distance < 30.48:
        stop()
        print("Obstacle detected")
    else:
        forward()
        print("Path clear")

def avoid_obstacle():
    distance = get_distance()
    if distance <= 30.48:
        stop()
        time.sleep(1)
        turn_right()
    else:
        forward()

while True:
    avoid_obstacle()


apple = detect_apple()
if apple:
    robot.move(apple.x, apple.y)
    gripper.open()
    gripper.close()

import cv2
camera = cv2.VideoCapture(0)
ret, frame = camera.read()
apple = detect_apple(frame)
print("Apple detected")

import rospy
rospy.init_node("apple_robot")
apple = detect_apple()
if apple:
    move_robot(apple)

apple = detect_apple()
x, y, z = get_position(apple)
arm.move_to(x, y, z)
arm.gripper_close()

import pyfirmata
board = pyfirmata.Arduino('COM3')
finger = board.get_pin('d:3:o')
finger.write(1)
print("Finger Up")


import pyfirmata
board = pyfirmata.Arduino('COM3')
finger = board.get_pin('d:3:o')
finger.write(0)
print("Finger Down")

import pyfirmata
board = pyfirmata.Arduino('COM3')
finger = board.get_pin('d:5:o')
finger.write(1)
print("Finger Open")

def robot_blink():
    return "Blinking eyes"

def robot_move_eyes(direction):
    return direction

def image_sensing(camera):
    return camera.read()

def object_detection(image):
    return detect_objects(image)

def detect_face(image):
    return face_detector.detect(image)

def track_object(target):
    return robot_camera.follow(target)

def control_head(angle):
    return robot_head.rotate(angle)

def change_eye_color(color):
    return robot_eyes.set_color(color)


def detect_motion(sensor):
    return sensor.read_motion()

def recognize_voice(audio):
    return voice_recognition(audio)

def avoid_obstacle(distance):
    return distance < 20

def move_robot(speed):
    return motors.set_speed(speed)


import open3d as o3d
import numpy as np
p = np.random.rand(1000, 3)
cloud = o3d.geometry.PointCloud()
cloud.points = o3d.utility.Vector3dVector(p)
o3d.visualization.draw_geometries([cloud])

import cv2
import matplotlib.pyplot as plt
img = cv2.imread("robot.jpg")
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Robot Camera Sensing"); plt.show()

import numpy as np
import matplotlib.pyplot as plt
r = np.linspace(0, 5, 100)
t = np.linspace(0, 2*np.pi, 100)
R, T = np.meshgrid(r, t)
ax = plt.figure().add_subplot(projection='3d')
ax.plot_surface(R*np.cos(T), R*np.sin(T), 0*R)
plt.show()

import numpy as np
import matplotlib.pyplot as plt
x, y = np.meshgrid(range(20), range(20))
z = np.exp(-((x-10)**2+(y-10)**2)/20)
ax = plt.figure().add_subplot(projection='3d')
ax.plot_surface(x, y, z, cmap='hot'); plt.show()

battery = 20
if battery < 30:
    print("Charge battery")
else:
    print("Battery is okay")
print("Robot makes a decision")


obstacle = True
if obstacle:
    print("Turn left")
else:
    print("Move forward")
print("Obstacle problem solved")


experience = 5
if experience > 3:
    print("Robot learned")
else:
    print("Robot needs practice")
print("Learning completed")

class Robot:
    def __init__(self, name, type, speed, power):
        self.name, self.type, self.speed, self.power = name, type, speed, power

r1 = Robot("Robo1", "Industrial", 10, 100)
r2 = Robot("Robo2", "Service", 5, 50)
r3 = Robot("Robo3", "Humanoid", 8, 80)
r4 = Robot("Robo4", "Mobile", 6, 60)


class HumanoidRobot:
    def free_time(self):
        print("Robot is silent")
        print("Robot is observing surroundings")
        print("Robot is standing calmly")
        print("Robot is waiting for the next activity")

robot = HumanoidRobot()
robot.free_time()

def idle_mode(self):
    self.speak = False
    self.movement = False
    self.observe_surroundings()
    self.wait_for_command()


def waiting_mode(self):
    print("Robot is waiting calmly...")
    self.speak = False
    self.movement = False
    self.wait_for_command()


import rclpy
from rclpy.node import Node
class Walking(Node):
    def __init__(self):
        super().__init__('walking')
        self.get_logger().info('Humanoid walking')


import rclpy
from sensor_msgs.msg import Image
from rclpy.node import Node
class Depth(Node):
    def __init__(self):
        super().__init__('depth_sensor')


import rclpy
from rclpy.node import Node
class Arm(Node):
    def __init__(self):
        super().__init__('arm')
        self.get_logger().info('Moving arms')


6import rclpy
from rclpy.node import Node
class Head(Node):
    def __init__(self):
        super().__init__('head')
        self.get_logger().info('Moving head')

import rclpy
from rclpy.node import Node
class Voice(Node):
    def __init__(self):
        super().__init__('voice')
        self.get_logger().info('Voice control active')


import rclpy
from sensor_msgs.msg import Image
from rclpy.node import Node
class RGB(Node):
    def __init__(self):
        super().__init__('rgb_sensor')

import rclpy
from sensor_msgs.msg import Image
from rclpy.node import Node
class Thermal(Node):
    def __init__(self):
        super().__init__('thermal_sensor')


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class MyNode(Node):
    def __init__(self): super().__init__('my_node'); self.get_logger().info('Hello ROS 2')


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
node = Node('publisher')
pub = node.create_publisher(String, 'topic', 10)


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
node = Node('subscriber')
sub = node.create_subscription(String, 'topic', lambda msg: print(msg.data), 10)


import rclpy, cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
node = rclpy.create_node('image_analysis')
bridge = CvBridge()
node.create_subscription(Image, '/camera/image_raw', lambda m: [cv2.imshow(n, f(bridge.imgmsg_to_cv2(m, 'bgr8'))) for n,f in [('RGB',lambda x:x),('Gray',lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)),('Binary',lambda x:cv2.threshold(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),127,255,cv2.THRESH_BINARY)[1]),('Edges',lambda x:cv2.Canny(x,100,200))]], 10)
rclpy.spin(node)


import rclpy, cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
rclpy.init(); n=rclpy.create_node('image_node'); b=CvBridge()
n.create_subscription(Image,'/camera/image_raw',lambda m: (lambda x: (cv2.imshow('RGB',x),cv2.imshow('Gray',cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)),cv2.waitKey(1)))(b.imgmsg_to_cv2(m,'bgr8')),10)
rclpy.spin(n)

import rclpy, cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
rclpy.init(); n=rclpy.create_node('image_node'); b=CvBridge()
n.create_subscription(Image,'/camera/image_raw',lambda m: (lambda x: (cv2.imshow('RGB',x),cv2.imshow('Gray',cv2.cvtColor(x,6)),cv2.imshow('Binary',cv2.threshold(cv2.cvtColor(x,6),127,255,0)[1]),cv2.waitKey(1)))(b.imgmsg_to_cv2(m,'bgr8')),10)
rclpy.spin(n)

import rclpy, cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
rclpy.init(); n=rclpy.create_node('image_node'); b=CvBridge()
n.create_subscription(Image,'/camera/image_raw',lambda m: (lambda x: (cv2.imshow('RGB',x),cv2.imshow('Gray',cv2.cvtColor(x,6)),cv2.imshow('Binary',cv2.threshold(cv2.cvtColor(x,6),127,255,0)[1]),cv2.imshow('Edges',cv2.Canny(x,100,200)),cv2.waitKey(1)))(b.imgmsg_to_cv2(m,'bgr8')),10)
rclpy.spin(n)


import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray

class MotorController(Node):

    def __init__(self):
        super().__init__('motor_controller')

        self.sub = self.create_subscription(
            Float32MultiArray,
            '/motor_commands',
            self.motor_callback,
            10
        )

    def motor_callback(self, msg):
        if len(msg.data) != 6:
            self.get_logger().error("Expected 6 motor commands")
            return

        for i, speed in enumerate(msg.data):
            self.control_motor(i + 1, speed)

    def control_motor(self, motor_id, command):
        self.get_logger().info(
            f"Motor {motor_id}: Command = {command}"
        )
        # Send command to actual motor driver here

def main():
    rclpy.init()
    node = MotorController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()



import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
node = Node('dc_motor')
pub = node.create_publisher(Float32, '/dc_motor', 10)
msg = Float32()
msg.data = 75.0
pub.publish(msg)


import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
node = Node('stepper_motor')
pub = node.create_publisher(Int32, '/stepper', 10)
msg = Int32()
msg.data = 200
pub.publish(msg)

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
node = Node('servo_motor')
pub = node.create_publisher(Float32, '/servo', 10)
msg = Float32()
msg.data = 90.0
pub.publish(msg)

import psutil
battery = psutil.sensors_battery()
while True:
    print("Battery:", battery.percent, "%")
    battery = psutil.sensors_battery()


import random
while True:
    voltage = random.uniform(10.5, 12.6)
    print("Voltage:", round(voltage, 2), "V")


voltage = 12.2
if voltage >= 12.0: print("Battery: GOOD")
elif voltage >= 11.0: print("Battery: LOW")


battery = 15
if battery <= 20:
    print("WARNING: LOW BATTERY!")
else:
    print("Battery: NORMAL")
else: print("Battery: CRITICAL")


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
rclpy.init()
node = Node('publisher')
pub = node.create_publisher(String, 'topic', 10)
msg = String(); msg.data = "Hello Robot"
pub.publish(msg)


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
rclpy.init()
node = Node('subscriber')
sub = node.create_subscription(String, 'topic', lambda msg: print(msg.data), 10)
rclpy.spin(node)


import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
rclpy.init()
node = Node('service_server')
srv = node.create_service(AddTwoInts, 'add', lambda req, res: (setattr(res, 'sum', req.a + req.b) or res))
rclpy.spin(node)


import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
rclpy.init()
node = Node('service_client')
client = node.create_client(AddTwoInts, 'add')


import rospy
from urdf_parser_py.urdf import URDF
robot = URDF.from_xml_file("robot.urdf")
print("Robot Name:", robot.name)
print("Links:", robot.link_map.keys())
print("Joints:", robot.joint_map.keys())
for link in robot.links:
    print("Link:", link.name)
for joint in robot.joints:
    print("Joint:", joint.name)


import rospy
from geometry_msgs.msg import Pose
rospy.init_node('robot_position')
pub = rospy.Publisher('/robot_pose', Pose, queue_size=10)
rate = rospy.Rate(10)
while not rospy.is_shutdown():
    pose = Pose()
    pose.position.x = 1.0
    pose.position.y = 2.0
    pose.position.z = 0.0
    pub.publish(pose)
    rate.sleep()


import rospy
from geometry_msgs.msg import Twist
rospy.init_node('robot_move')
pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
rate = rospy.Rate(10)
while not rospy.is_shutdown():
    move = Twist()
    move.linear.x = 0.5
    move.angular.z = 0.2
    pub.publish(move)
    rate.sleep()

import rospy
from visualization_msgs.msg import Marker
rospy.init_node('robot_marker')
pub = rospy.Publisher('/visualization_marker', Marker, queue_size=10)
marker = Marker()
marker.header.frame_id = "base_link"
marker.type = Marker.CUBE
marker.action = Marker.ADD
marker.scale.x = 1.0
marker.scale.y = 0.5
marker.scale.z = 0.5
marker.color.r = 1.0
marker.color.a = 1.0
pub.publish(marker)



import rclpy
from rclpy.node import Node

class MyNode(Node):

    def __init__(self):
        super().__init__('my_python_node')
        self.get_logger().info('Hello ROS 2!')

def main(args=None):
    rclpy.init(args=args)

    node = MyNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node):

    def __init__(self):
        super().__init__('publisher_node')

        self.publisher = self.create_publisher(
            String, 'chatter', 10
        )

        self.timer = self.create_timer(1.0, self.publish_message)
        self.count = 0

    def publish_message(self):
        msg = String()
        msg.data = f'Hello ROS 2 {self.count}'

        self.publisher.publish(msg)
        self.get_logger().info(msg.data)

        self.count += 1

def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):

    def __init__(self):
        super().__init__('subscriber_node')

        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.callback,
            10
        )

    def callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PublisherNode(Node):

    def __init__(self):
        super().__init__('publisher_node')

        self.publisher = self.create_publisher(
            String, 'chatter', 10
        )

        self.timer = self.create_timer(1.0, self.publish_message)
        self.count = 0

    def publish_message(self):
        msg = String()
        msg.data = f'Hello ROS 2 {self.count}'

        self.publisher.publish(msg)
        self.get_logger().info(msg.data)

        self.count += 1

def main(args=None):
    rclpy.init(args=args)
    node = PublisherNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):

    def __init__(self):
        super().__init__('subscriber_node')

        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.callback,
            10
        )

    def callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = SubscriberNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node
from visualization_msgs.msg import Marker


class RvizMarker(Node):

    def __init__(self):
        super().__init__('rviz_marker')

        self.publisher = self.create_publisher(
            Marker,
            '/visualization_marker',
            10
        )

        self.timer = self.create_timer(1.0, self.publish_marker)

    def publish_marker(self):
        marker = Marker()

        marker.header.frame_id = 'map'
        marker.header.stamp = self.get_clock().now().to_msg()

        marker.ns = 'basic_shapes'
        marker.id = 0
        marker.type = Marker.CUBE
        marker.action = Marker.ADD

        marker.pose.position.x = 1.0
        marker.pose.position.y = 1.0
        marker.pose.position.z = 0.5

        marker.pose.orientation.w = 1.0

        marker.scale.x = 1.0
        marker.scale.y = 1.0
        marker.scale.z = 1.0

        marker.color.r = 0.0
        marker.color.g = 1.0
        marker.color.b = 0.0
        marker.color.a = 1.0

        self.publisher.publish(marker)


def main():
    rclpy.init()
    node = RvizMarker()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
         
import rclpy
from rclpy.node import Node
import numpy as np

from sensor_msgs.msg import PointCloud2
from sensor_msgs_py import point_cloud2
from std_msgs.msg import Header


class LidarPublisher(Node):

    def __init__(self):
        super().__init__('lidar_publisher')

        self.publisher = self.create_publisher(
            PointCloud2,
            '/lidar_points',
            10
        )

        self.timer = self.create_timer(0.1, self.publish_cloud)

    def publish_cloud(self):

        points = []

        for angle in np.linspace(0, 2*np.pi, 360):
            x = 5.0 * np.cos(angle)
            y = 5.0 * np.sin(angle)
            z = 0.0

            points.append([x, y, z])

        header = Header()
        header.stamp = self.get_clock().now().to_msg()
        header.frame_id = 'map'

        cloud = point_cloud2.create_cloud_xyz32(
            header,
            points
        )

        self.publisher.publish(cloud)


def main():
    rclpy.init()

    node = LidarPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
 
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2


class LidarVisualizer(Node):

    def __init__(self):
        super().__init__('lidar_visualizer')

        self.sub = self.create_subscription(
            PointCloud2,
            '/velodyne_points',
            self.callback,
            10
        )

        self.pub = self.create_publisher(
            PointCloud2,
            '/lidar_visualization',
            10
        )

    def callback(self, msg):

        self.pub.publish(msg)

        self.get_logger().info(
            f'LiDAR points received: {msg.width * msg.height}'
        )


def main():
    rclpy.init()

    node = LidarVisualizer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node


class HelloNode(Node):

    def __init__(self):
        super().__init__('hello_node')
        self.get_logger().info('Hello from ROS 2 Python!')


def main(args=None):
    rclpy.init(args=args)

    node = HelloNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Listener(Node):

    def __init__(self):
        super().__init__('listener')

        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        self.get_logger().info(f'Received: {msg.data}')


def main(args=None):
    rclpy.init(args=args)

    node = Listener()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class AddServer(Node):

    def __init__(self):
        super().__init__('add_server')

        self.service = self.create_service(
            AddTwoInts,
            'add_two_ints',
            self.add_callback
        )

        self.get_logger().info('Addition service ready')

    def add_callback(self, request, response):
        response.sum = request.a + request.b

        self.get_logger().info(
            f'{request.a} + {request.b} = {response.sum}'
        )

        return response


def main(args=None):
    rclpy.init(args=args)

    node = AddServer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
rclpy.init()
node = Node('publisher')

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
rclpy.init()
node = Node('subscriber')

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
rclpy.init()
node = Node('service_server')

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class NeckMoments(Node):
    def __init__(self):
        super().__init__('neck_moments')
        self.pub = self.create_publisher(String, '/neck_moments', 10)
        self.timer = self.create_timer(1.0, self.publish_moment)
        self.moments = ['Flexion', 'Extension', 'Rotation', 'Lateral Flexion']
        self.i = 0

    def publish_moment(self):
        msg = String()
        msg.data = self.moments[self.i % 4]
        self.pub.publish(msg)
        self.i += 1

rclpy.init()
rclpy.spin(NeckMoments())
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class NeckExtension(Node):
    def __init__(self):
        super().__init__('neck_extension')
        self.pub = self.create_publisher(String, 'neck_movement', 10)
        self.pub.publish(String(data='Neck Extension'))

rclpy.init()
node = NeckExtension()
rclpy.spin(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class NeckRotation(Node):
    def __init__(self):
        super().__init__('neck_rotation')
        self.pub = self.create_publisher(String, 'neck_movement', 10)
        self.pub.publish(String(data='Neck Rotation'))

rclpy.init()
node = NeckRotation()
rclpy.spin(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class LegMotion(Node):
    def __init__(self):
        super().__init__('leg_motion')
        self.pub = self.create_publisher(JointState, '/joint_states', 10)
        self.timer = self.create_timer(1.0, self.move_leg)
        self.types = ['forward', 'backward', 'left', 'right']
    def move_leg(self):
        msg = JointState()
        msg.name = ['hip', 'knee']
        msg.position = [0.5, -0.5]
        self.pub.publish(msg)
        self.get_logger().info('Leg moving')
rclpy.init()
rclpy.spin(LegMotion())

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class LegRotate(Node):
    def __init__(self):
        super().__init__('leg_rotate')
        self.pub = self.create_publisher(JointState, '/joint_states', 10)
        self.timer = self.create_timer(1.0, self.rotate)
    def rotate(self):
        msg = JointState()
        msg.name = ['hip', 'knee']
        msg.position = [1.0, -0.5]
        self.pub.publish(msg)
        self.get_logger().info('Leg rotating')
rclpy.init()
rclpy.spin(LegRotate())


import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class LegSquat(Node):
    def __init__(self):
        super().__init__('leg_squat')
        self.pub = self.create_publisher(JointState, '/joint_states', 10)
        self.timer = self.create_timer(1.0, self.squat)
    def squat(self):
        msg = JointState()
        msg.name = ['hip', 'knee']
        msg.position = [0.3, 1.0]
        self.pub.publish(msg)
        self.get_logger().info('Leg squatting')
rclpy.init()
rclpy.spin(LegSquat())

import rclpy
from rclpy.node import Node
class Hand(Node):
    def __init__(self):
        super().__init__('open_hand')
        self.get_logger().info("Open Hand")
rclpy.init()

import rclpy
from rclpy.node import Node
class Hand(Node):
    def __init__(self):
        super().__init__('close_hand')
        self.get_logger().info("Close Hand")
rclpy.init()

import rclpy
from rclpy.node import Node
class Hand(Node):
    def __init__(self):
        super().__init__('left_hand')
        self.get_logger().info("Move Left")
rclpy.init()

import rclpy
from rclpy.node import Node
class Hand(Node):
    def __init__(self):
        super().__init__('right_hand')
        self.get_logger().info("Move Right")
rclpy.init()

import rclpy
from rclpy.node import Node
class Hand(Node):
    def __init__(self):
        super().__init__('hand_up')
        self.get_logger().info("Hand Up")

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class HandFingerMotions(Node):
    def __init__(self):
        super().__init__('hand_finger_motions')
        self.pub = self.create_publisher(String, '/hand_motion', 10)
        self.timer = self.create_timer(1.0, self.move_fingers)

    def move_fingers(self):
        for motion in ['OPEN', 'CLOSE', 'THUMB_UP', 'POINT']:
            msg = String()
            msg.data = motion
            self.pub.publish(msg)
            self.get_logger().info(f'Finger Motion: {motion}')

def main():
    rclpy.init()
    rclpy.spin(HandFingerMotions())
    rclpy.shutdown()

if __name__ == '__main__':
    main()


msg = String()
msg.data = "CLOSE"
self.pub.publish(msg)
self.get_logger().info("Closing fingers")
self.get_logger().info("Hand closed")
self.get_logger().info("Motion completed")


msg = String()
msg.data = "THUMB_UP"
self.pub.publish(msg)
self.get_logger().info("Thumb moving up")
self.get_logger().info("Thumb raised")
self.get_logger().info("Motion completed")


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.pub = self.create_publisher(String, 'topic', 10)


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.sub = self.create_subscription(String, 'topic', self.callback, 10)

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
class Service(Node):
    def __init__(self):
        super().__init__('service')
        self.srv = self.create_service(AddTwoInts, 'add', self.callback)

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Forward(Node):
    def __init__(self):
        super().__init__('forward_walk')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.walk)
    def walk(self):
        msg = Twist()
        msg.linear.x = 0.2
        self.pub.publish(msg)

rclpy.init()
rclpy.spin(Forward())

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Backward(Node):
    def __init__(self):
        super().__init__('backward_walk')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.walk)
    def walk(self):
        msg = Twist()
        msg.linear.x = -0.2
        self.pub.publish(msg)

rclpy.init()
rclpy.spin(Backward())

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Left(Node):
    def __init__(self):
        super().__init__('left_walk')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.walk)
    def walk(self):
        msg = Twist()
        msg.angular.z = 0.5
        self.pub.publish(msg)

rclpy.init()
rclpy.spin(Left())


import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

rclpy.init()
node = Node('walking_controller')
pub = node.create_publisher(Twist, '/cmd_vel', 10)
msg = Twist()
msg.linear.x = 0.3; pub.publish(msg)   # Forward
msg.linear.x = -0.3; pub.publish(msg)  # Backward
msg.linear.x = 0.0; msg.linear.y = 0.3; pub.publish(msg)  # Left
msg.linear.y = -0.3; pub.publish(msg)  # Right


import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Walk(Node):
 def __init__(self):
  super().__init__('walking')
  self.pub = self.create_publisher(Twist,'/cmd_vel',10)
 def move(self,x,y):
  msg=Twist(); msg.linear.x=x; msg.linear.y=y
  self.pub.publish(msg)

rclpy.init()
robot=Walk()
robot.move(0.3,0.0)   # Forward
robot.move(-0.3,0.0)  # Backward
robot.move(0.0,0.3)   # Left
robot.move(0.0,-0.3)  # Right


import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class Walk(Node):
 def __init__(self):
  super().__init__('walk')
  self.pub=self.create_publisher(Twist,'/cmd_vel',10)
  self.timer=self.create_timer(1.0,self.walk)
  self.i=0
 def walk(self):
  msg=Twist()
  directions=[(0.3,0),(-0.3,0),(0,0.3),(0,-0.3)]
  msg.linear.x,msg.linear.y=directions[self.i]
  self.pub.publish(msg)
  self.i=(self.i+1)%4

rclpy.init()
node=Walk()
rclpy.spin(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

class ArmPublisher(Node):
    def __init__(self):
        super().__init__('arm_publisher')
        self.pub = self.create_publisher(Float64MultiArray, '/arm_commands', 10)
        self.timer = self.create_timer(1.0, self.move_arm)
    def move_arm(self):
        msg = Float64MultiArray()
        msg.data = [0.5, 0.3, 0.2]
        self.pub.publish(msg)

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

class ArmSubscriber(Node):
    def __init__(self):
        super().__init__('arm_subscriber')
        self.sub = self.create_subscription(
            Float64MultiArray, '/arm_commands', self.callback, 10)
    def callback(self, msg):
        self.get_logger().info(f'Joint positions: {msg.data}')

import rclpy
from rclpy.node import Node

class ArmMovement(Node):
    def __init__(self):
        super().__init__('arm_movement')
        self.angle = 0.0
        self.timer = self.create_timer(1.0, self.move)
    def move(self):
        self.angle += 0.1
        self.get_logger().info(f'Arm angle: {self.angle}')

import cv2
img = cv2.imread("robot.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5,5), 0)
cv2.imshow("Processed Image", blur)
cv2.waitKey(0)

import cv2
img = cv2.imread("robot.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 100, 200)
cv2.imshow("Object Detection", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

import cv2
import numpy as np
img = cv2.imread("robot.jpg")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower = np.array([0, 100, 100])
upper = np.array([10, 255, 255])
mask = cv2.inRange(hsv, lower, upper)
cv2.imshow("Color Detection", mask)
cv2.waitKey(0)


import pyttsx3
import rclpy
from rclpy.node import Node
class Speaker(Node):
    def __init__(self):
        super().__init__('speaker')
        self.engine = pyttsx3.init()
        self.engine.say("Hello ROS2")
        self.engine.runAndWait()
rclpy.init()
node = Speaker()
rclpy.spin_once(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class Speaker(Node):
    def __init__(self):
        super().__init__('speaker')
        self.pub = self.create_publisher(String, 'speech', 10)
        msg = String()
        msg.data = "Hello everyone"
        self.pub.publish(msg)
rclpy.init()
node = Speaker()
rclpy.spin_once(node)

import rclpy
import pyttsx3
from rclpy.node import Node
from std_msgs.msg import String
class Speaker(Node):
    def __init__(self):
        super().__init__('speaker')
        self.engine = pyttsx3.init()
        self.create_subscription(String, 'speech', self.callback, 10)
    def callback(self, msg):
        self.engine.say(msg.data)
        self.engine.runAndWait()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.pub = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(1.0, self.publish)
    def publish(self):
        msg = String()
        msg.data = "Hello ROS 2"
        self.pub.publish(msg)
rclpy.init()
node = Talker()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class Listener(Node):
    def __init__(self):
        super().__init__('listener')
        self.create_subscription(String, 'topic', self.callback, 10)
    def callback(self, msg):
        self.get_logger().info(msg.data)
rclpy.init()
node = Listener()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
class Server(Node):
    def __init__(self):
        super().__init__('server')
        self.create_service(AddTwoInts, 'add', self.add)
    def add(self, request, response):
        response.sum = request.a + request.b
        return response
rclpy.init()
node = Server()
rclpy.spin(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Publisher(Node):
    def __init__(self):
        super().__init__('publisher')
        self.pub = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(1.0, self.publish)
    def publish(self):
        msg = String()
        msg.data = 'Hello ROS2'
        self.pub.publish(msg)
         
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Subscriber(Node):
    def __init__(self):
        super().__init__('subscriber')
        self.sub = self.create_subscription(
            String, 'topic', self.callback, 10)
    def callback(self, msg):
        self.get_logger().info(msg.data)
rclpy.init()
rclpy.spin(Subscriber())
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Server(Node):
    def __init__(self):
        super().__init__('server')
        self.srv = self.create_service(
            AddTwoInts, 'add', self.add)
    def add(self, request, response):
        response.sum = request.a + request.b
        return response
rclpy.init()
rclpy.spin(Server())
rclpy.shutdown()

import rclpy
from rclpy.node import Node

from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint


class NeckControl(Node):

    def __init__(self):
        super().__init__('neck_control')

        self.publisher = self.create_publisher(
            JointTrajectory,
            '/neck_controller/joint_trajectory',
            10
        )

        self.timer = self.create_timer(2.0, self.move_neck)

        self.positions = [
            [0.5, 0.0],    # Turn left
            [-0.5, 0.0],   # Turn right
            [0.0, 0.3],    # Look up
            [0.0, -0.3],   # Look down
            [0.0, 0.0]     # Center
        ]

        self.index = 0

    def move_neck(self):

        msg = JointTrajectory()

        msg.joint_names = [
            'neck_pan_joint',
            'neck_tilt_joint'
        ]

        point = JointTrajectoryPoint()

        point.positions = self.positions[self.index]
        point.time_from_start.sec = 1

        msg.points.append(point)

        self.publisher.publish(msg)

        self.get_logger().info(
            f'Neck position: {point.positions}'
        )

        self.index = (self.index + 1) % len(self.positions)


def main(args=None):

    rclpy.init(args=args)

    node = NeckControl()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()



import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

import sys
import termios
import tty


class KeyboardNeck(Node):

    def __init__(self):
        super().__init__('keyboard_neck')

        self.pub = self.create_publisher(
            JointTrajectory,
            '/neck_controller/joint_trajectory',
            10
        )

        self.pan = 0.0
        self.tilt = 0.0

    def publish_neck(self):

        msg = JointTrajectory()

        msg.joint_names = [
            'neck_pan_joint',
            'neck_tilt_joint'
        ]

        point = JointTrajectoryPoint()
        point.positions = [self.pan, self.tilt]
        point.time_from_start.sec = 1

        msg.points.append(point)

        self.pub.publish(msg)

        self.get_logger().info(
            f'Pan: {self.pan:.2f}, Tilt: {self.tilt:.2f}'
        )


def main():

    rclpy.init()

    node = KeyboardNeck()

    settings = termios.tcgetattr(sys.stdin)

    print("\nNECK CONTROL")
    print("a = Left | d = Right")
    print("w = Up   | s = Down")
    print("c = Center | q = Quit")

    try:
        while True:

            tty.setraw(sys.stdin.fileno())
            key = sys.stdin.read(1)
            termios.tcsetattr(
                sys.stdin, termios.TCSADRAIN, settings
            )

            if key == 'a':
                node.pan += 0.1

            elif key == 'd':
                node.pan -= 0.1

            elif key == 'w':
                node.tilt += 0.1

            elif key == 's':
                node.tilt -= 0.1

            elif key == 'c':
                node.pan = 0.0
                node.tilt = 0.0

            elif key == 'q':
                break

            node.pan = max(-1.0, min(1.0, node.pan))
            node.tilt = max(-0.5, min(0.5, node.tilt))

            node.publish_neck()

    finally:
        termios.tcsetattr(
            sys.stdin, termios.TCSADRAIN, settings
        )
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
     
import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Image
from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint

from cv_bridge import CvBridge
import cv2


class FaceTrackingNeck(Node):

    def __init__(self):
        super().__init__('face_tracking_neck')

        self.bridge = CvBridge()

        self.pan = 0.0
        self.tilt = 0.0

        self.image_sub = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )

        self.pub = self.create_publisher(
            JointTrajectory,
            '/neck_controller/joint_trajectory',
            10
        )

        self.face_detector = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            'haarcascade_frontalface_default.xml'
        )

    def image_callback(self, msg):

        frame = self.bridge.imgmsg_to_cv2(
            msg, 'bgr8'
        )

        gray = cv2.cvtColor(
            frame, cv2.COLOR_BGR2GRAY
        )

        faces = self.face_detector.detectMultiScale(
            gray, 1.3, 5
        )

        if len(faces) > 0:

            x, y, w, h = max(
                faces, key=lambda f: f[2] * f[3]
            )

            height, width = frame.shape[:2]

            center_x = x + w / 2
            center_y = y + h / 2

            error_x = (center_x - width / 2) / width
            error_y = (center_y - height / 2) / height

            self.pan -= error_x * 0.1
            self.tilt -= error_y * 0.1

            self.pan = max(-1.0, min(1.0, self.pan))
            self.tilt = max(-0.5, min(0.5, self.tilt))

            self.publish_neck()

            cv2.rectangle(
                frame, (x, y),
                (x + w, y + h), (0, 255, 0), 2
            )

        cv2.imshow('Face Tracking', frame)
        cv2.waitKey(1)

    def publish_neck(self):

        msg = JointTrajectory()

        msg.joint_names = [
            'neck_pan_joint',
            'neck_tilt_joint'
        ]

        point = JointTrajectoryPoint()
        point.positions = [self.pan, self.tilt]
        point.time_from_start.sec = 1

        msg.points.append(point)

        self.pub.publish(msg)


def main():

    rclpy.init()

    node = FaceTrackingNeck()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    cv2.destroyAllWindows()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
     
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Client(Node):
    def __init__(self):
        super().__init__('client')
        self.cli = self.create_client(AddTwoInts, 'add')
        while not self.cli.wait_for_service(1.0):
            pass
        req = AddTwoInts.Request()
        req.a, req.b = 5, 10
        self.future = self.cli.call_async(req)

rclpy.init()
node = Client()
rclpy.spin_until_future_complete(node, node.future)
print(node.future.result().sum)


import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from example_interfaces.action import Fibonacci

class Server(Node):
    def __init__(self):
        super().__init__('action_server')
        self.server = ActionServer(
            self, Fibonacci, 'fibonacci', self.execute)
    def execute(self, goal_handle):
        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = [0, 1, 1, 2, 3]
        return result

rclpy.init()
node = Server()
rclpy.spin(node)

import rclpy
from rclpy.node import Node

class TimerNode(Node):
    def __init__(self):
        super().__init__('timer_node')
        self.count = 0
        self.timer = self.create_timer(1.0, self.callback)
    def callback(self):
        self.count += 1
        self.get_logger().info(str(self.count))

rclpy.init()
node = TimerNode()
rclpy.spin(node)


import pyttsx3
engine = pyttsx3.init()
engine.say("Hello everyone")
engine.say("I am a ROS 2 robot")
engine.say("I can speak")
engine.say("How are you?")
engine.say("Welcome")
engine.runAndWait()

import rclpy
from geometry_msgs.msg import Twist
rclpy.init()
node = rclpy.create_node('forward')
pub = node.create_publisher(Twist, '/cmd_vel', 10)
msg = Twist()
msg.linear.x = 0.5
pub.publish(msg)
node.destroy_node()
rclpy.shutdown()


import rclpy
from geometry_msgs.msg import Twist
rclpy.init()
node = rclpy.create_node('turn')
pub = node.create_publisher(Twist, '/cmd_vel', 10)
msg = Twist()
msg.angular.z = 0.5
pub.publish(msg)
node.destroy_node()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Publisher(Node):
    def __init__(self):
        super().__init__('publisher')
        self.pub = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(1.0, self.publish)
    def publish(self):
        msg = String()
        msg.data = 'Hello ROS 2'
        self.pub.publish(msg)
        self.get_logger().info(msg.data)

rclpy.init()
node = Publisher()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Subscriber(Node):
    def __init__(self):
        super().__init__('subscriber')
        self.sub = self.create_subscription(
            String, 'topic', self.callback, 10)
    def callback(self, msg):
        self.get_logger().info(msg.data)

rclpy.init()
node = Subscriber()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Server(Node):
    def __init__(self):
        super().__init__('server')
        self.srv = self.create_service(
            AddTwoInts, 'add', self.callback)
    def callback(self, request, response):
        response.sum = request.a + request.b
        return response

rclpy.init()
node = Server()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Publisher(Node):
    def __init__(self):
        super().__init__('robot_publisher')
        self.pub = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(1.0, self.send)
    def send(self):
        msg = String()
        msg.data = "Hello Robot"
        self.pub.publish(msg)
rclpy.init()
rclpy.spin(Publisher())

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Subscriber(Node):
    def __init__(self):
        super().__init__('robot_subscriber')
        self.sub = self.create_subscription(String, 'topic', self.receive, 10)
    def receive(self, msg):
        self.get_logger().info(msg.data)
rclpy.init()
rclpy.spin(Subscriber())

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Server(Node):
    def __init__(self):
        super().__init__('robot_server')
        self.srv = self.create_service(AddTwoInts, 'add', self.callback)
    def callback(self, request, response):
        response.sum = request.a + request.b
        return response
rclpy.init()
rclpy.spin(Server())


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class RobotPublisher(Node):
 def __init__(self):
  super().__init__('robot_publisher')
  self.pub=self.create_publisher(String,'robot_topic',10)
  self.timer=self.create_timer(1.0,self.send)
 def send(self):
  msg=String(); msg.data='Robot Running'
  self.pub.publish(msg)
rclpy.init(); rclpy.spin(RobotPublisher())


import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class RobotSubscriber(Node):
 def __init__(self):
  super().__init__('robot_subscriber')
  self.create_subscription(String,'robot_topic',self.receive,10)
 def receive(self,msg):
  self.get_logger().info(msg.data)
rclpy.init(); rclpy.spin(RobotSubscriber())


import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
rclpy.init()
node=Node('robot_movement')
pub=node.create_publisher(Twist,'cmd_vel',10)
msg=Twist()
msg.linear.x=0.5
msg.angular.z=0.0
def move():
 pub.publish(msg)
node.create_timer(0.1,move)
rclpy.spin(node)


import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node

rclpy.init()
node = Node('forward_robot')
pub = node.create_publisher(Twist, '/cmd_vel', 10)
msg = Twist()
msg.linear.x = 0.5
pub.publish(msg)
rclpy.spin_once(node, timeout_sec=2)
rclpy.shutdown()

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node

rclpy.init()
node = Node('backward_robot')
pub = node.create_publisher(Twist, '/cmd_vel', 10)
msg = Twist()
msg.linear.x = -0.5
pub.publish(msg)
rclpy.spin_once(node, timeout_sec=2)
rclpy.shutdown()


import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node

rclpy.init()
node = Node('left_robot')
pub = node.create_publisher(Twist, '/cmd_vel', 10)
msg = Twist()
msg.angular.z = 0.5
pub.publish(msg)
rclpy.spin_once(node, timeout_sec=2)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
rclpy.init()
node = Node('robot_standup')
pub = node.create_publisher(String, '/robot/action', 10)
msg = String()
msg.data = 'stand_up'
pub.publish(msg)
node.get_logger().info('Robot standing up')
rclpy.spin_once(node)

import rclpy
from rclpy.node import Node
class Robot(Node):
    def __init__(self):
        super().__init__('standup')
        self.timer = self.create_timer(2.0, self.stand)
    def stand(self):
        self.get_logger().info('Robot stand up')
rclpy.init()
rclpy.spin(Robot())


import rclpy
from rclpy.node import Node
class Robot(Node):
    def __init__(self):
        super().__init__('robot')
        self.standing = False
    def stand_up(self):
        self.standing = True
        self.get_logger().info('Standing')
rclpy.init()
robot = Robot()
robot.stand_up()
robot.destroy_node()


import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class Client(Node):
    def __init__(self):
        super().__init__('client')
        self.cli = self.create_client(AddTwoInts, 'add')
        while not self.cli.wait_for_service(1.0):
            pass
        req = AddTwoInts.Request()
        req.a, req.b = 5, 3
        self.future = self.cli.call_async(req)
rclpy.init()
node = Client()
rclpy.spin_until_future_complete(node, node.future)
print(node.future.result().sum)
rclpy.shutdown()


import rclpy
from rclpy.node import Node

class TimerNode(Node):
    def __init__(self):
        super().__init__('timer_node')
        self.timer = self.create_timer(1.0, self.callback)
    def callback(self):
        self.get_logger().info('Timer Running')
rclpy.init()
rclpy.spin(TimerNode())
rclpy.shutdown()

import rclpy
from rclpy.node import Node

class ParamNode(Node):
    def __init__(self):
        super().__init__('param_node')
        self.declare_parameter('speed', 10)
        value = self.get_parameter('speed').value
        self.get_logger().info(str(value))
rclpy.init()
rclpy.spin(ParamNode())
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(image)
        for obj in results[0].boxes:
            name = self.model.names[int(obj.cls[0])]
            if name in ['person', 'car', 'bottle', 'chair']:
                self.get_logger().info(f'Object detected: {name}')

rclpy.init()
node = ObjectDetector()
rclpy.spin(node)
rclpy.shutdown()
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('detector')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.callback, 10)

    def callback(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        for box in self.model(img)[0].boxes:
            name = self.model.names[int(box.cls[0])]
            if name in ['person', 'car', 'bottle', 'chair']:
                self.get_logger().info(f'{name}: {float(box.conf[0]):.2f}')

rclpy.init()
rclpy.spin(Detector())
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class Counter(Node):
    def __init__(self):
        super().__init__('object_counter')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        counts = {'person': 0, 'car': 0, 'bottle': 0, 'chair': 0}
        for box in self.model(img)[0].boxes:
            name = self.model.names[int(box.cls[0])]
            if name in counts: counts[name] += 1
        self.get_logger().info(str(counts))

rclpy.init()
node = Counter()
rclpy.spin(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.pub = self.create_publisher(String, '/object_type', 10)
        self.timer = self.create_timer(1.0, self.detect)

    def detect(self):
        objects = ['Bottle', 'Person', 'Chair', 'Box']
        msg = String()
        msg.data = objects[0]
        self.pub.publish(msg)
        self.get_logger().info(f'Object: {msg.data}')

rclpy.init()
node = ObjectDetector()
rclpy.spin(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(frame)
        for obj in results[0].boxes:
            name = self.model.names[int(obj.cls[0])]
            if name in ['person', 'bottle', 'chair', 'book']:
                self.get_logger().info(f'Detected: {name}')

rclpy.init()
node = Detector()
rclpy.spin(node)


import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('detector')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.callback, 10)

    def callback(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(img)
        for box in results[0].boxes:
            name = self.model.names[int(box.cls[0])]
            conf = float(box.conf[0])
            self.get_logger().info(f'{name}: {conf:.2f}')

rclpy.init()
node = Detector()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class DogDetector(Node):
    def __init__(self):
        super().__init__('dog_detector')
        self.pub = self.create_publisher(String, '/detected_object', 10)
        self.create_timer(1.0, self.detect)

    def detect(self):
        msg = String()
        msg.data = 'Dog Detected'
        self.pub.publish(msg)
        self.get_logger().info('Dog Detected')

rclpy.init()
rclpy.spin(DogDetector())
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class CatDetector(Node):
    def __init__(self):
        super().__init__('cat_detector')
        self.pub = self.create_publisher(String, '/detected_object', 10)
        self.create_timer(1.0, self.detect)

    def detect(self):
        msg = String()
        msg.data = 'Cat Detected'
        self.pub.publish(msg)
        self.get_logger().info('Cat Detected')

rclpy.init()
rclpy.spin(CatDetector())
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MangoDetector(Node):
    def __init__(self):
        super().__init__('mango_detector')
        self.pub = self.create_publisher(String, '/detected_object', 10)
        self.create_timer(1.0, self.detect)

    def detect(self):
        msg = String()
        msg.data = 'Mango Detected'
        self.pub.publish(msg)
        self.get_logger().info('Mango Detected')

rclpy.init()
rclpy.spin(MangoDetector())
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for box in r.boxes:
                    cls = int(box.cls[0])
                    if cls in [0, 2, 5, 7]: print(self.model.names[cls])
            cv2.imshow('Detection', frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = ObjectDetector()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class PersonDetector(Node):
    def __init__(self):
        super().__init__('person_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for b in r.boxes:
                    if int(b.cls[0]) == 0:
                        print("Person detected")
            cv2.imshow("Person Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = PersonDetector()


import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class CarDetector(Node):
    def __init__(self):
        super().__init__('car_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for b in r.boxes:
                    if int(b.cls[0]) == 2:
                        print("Car detected")
            cv2.imshow("Car Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = CarDetector()


import rclpy, cv2
from rclpy.node import Node
from ultralytics import YOLO

rclpy.init()
model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret: break
    results = model(frame, classes=[7])
    cv2.imshow("Truck Detection", results[0].plot())
    if cv2.waitKey(1) == 27: break
cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()

import rclpy, cv2
from ultralytics import YOLO

rclpy.init()
model = YOLO('best.pt')  # Custom train model
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret: break
    results = model(frame)
    cv2.imshow("Train Detection", results[0].plot())
    if cv2.waitKey(1) == 27: break
cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()

import rclpy, cv2
from ultralytics import YOLO

rclpy.init()
model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret: break
    results = model(frame, classes=[67])
    cv2.imshow("Mobile Detection", results[0].plot())
    if cv2.waitKey(1) == 27: break
cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame, classes=[0, 1, 2, 3])
            cv2.imshow("Detection", results[0].plot())
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = ObjectDetector()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class BicycleDetector(Node):
    def __init__(self):
        super().__init__('bicycle_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret:
                break
            results = self.model(frame, classes=[1])
            cv2.imshow('Bicycle Detection', results[0].plot())
            if cv2.waitKey(1) == 27:
                break

rclpy.init()
node = BicycleDetector()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2
class HomeDetector(Node):
 def __init__(self):
  super().__init__('home_detector')
  self.model=YOLO('yolov8n.pt')
  cap=cv2.VideoCapture(0)
  while True:
   ret,frame=cap.read()
   if not ret: break
   result=self.model(frame,classes=[56,57,59,62,63])
   cv2.imshow('Home Detection',result[0].plot())
   if cv2.waitKey(1)==27: break
rclpy.init(); node=HomeDetector(); rclpy.spin(node); rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class FoodDetection(Node):
    def __init__(self):
        super().__init__('food_detection')
        self.model = YOLO('food.pt')
        self.cap = cv2.VideoCapture(0)

    def detect(self):
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for b in r.boxes:
                    print(self.model.names[int(b.cls[0])])
            cv2.imshow("Food Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = FoodDetection()
node.detect()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class PizzaDetection(Node):
    def __init__(self):
        super().__init__('pizza_detection')
        self.model = YOLO('food.pt')
        self.cap = cv2.VideoCapture(0)

    def detect(self):
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for b in r.boxes:
                    if self.model.names[int(b.cls[0])] == 'pizza':
                        print("Pizza Detected!")
            cv2.imshow("Pizza Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = PizzaDetection()
node.detect()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class BurgerDetection(Node):
    def __init__(self):
        super().__init__('burger_detection')
        self.model = YOLO('food.pt')
        self.cap = cv2.VideoCapture(0)

    def detect(self):
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for b in r.boxes:
                    if self.model.names[int(b.cls[0])] == 'burger':
                        print("Burger Detected!")
            cv2.imshow("Burger Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = BurgerDetection()
node.detect()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class WaterDetector(Node):
    def __init__(self):
        super().__init__('water_detector')
        self.model = YOLO('best.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                print(r.boxes)
            cv2.imshow("Water Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = WaterDetector()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class GlassDetector(Node):
    def __init__(self):
        super().__init__('glass_detector')
        self.model = YOLO('best.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                print(r.boxes)
            cv2.imshow("Glass Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = GlassDetector()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class StrawDetector(Node):
    def __init__(self):
        super().__init__('straw_detector')
        self.model = YOLO('best.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                print(r.boxes)
            cv2.imshow("Straw Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = StrawDetector()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2
class FishDetection(Node):
    def __init__(self):
        super().__init__('fish_detection')
        self.model = YOLO('fish_model.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            cv2.imshow("Fish Detection", results[0].plot())
            cv2.waitKey(1)
rclpy.init()
node = FishDetection()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2
class ChickenDetection(Node):
    def __init__(self):
        super().__init__('chicken_detection')
        self.model = YOLO('chicken_model.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            cv2.imshow("Chicken Detection", results[0].plot())
            cv2.waitKey(1)
rclpy.init()
node = ChickenDetection()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2
class EggDetection(Node):
    def __init__(self):
        super().__init__('egg_detection')
        self.model = YOLO('egg_model.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            cv2.imshow("Egg Detection", results[0].plot())
            cv2.waitKey(1)
rclpy.init()
node = EggDetection()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class FireDetector(Node):
    def __init__(self):
        super().__init__('fire_detector')
        self.model = YOLO('fire.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                r.show()
            cv2.waitKey(1)

rclpy.init()
node = FireDetector()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
import cv2

rclpy.init()
node = Node('light_detector')
cap = cv2.VideoCapture(0)
while rclpy.ok():
    ret, frame = cap.read()
    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        brightness = gray.mean()
        print("LIGHT ON" if brightness > 100 else "LIGHT OFF")
rclpy.shutdown()

import rclpy
from rclpy.node import Node
import cv2
rclpy.init()
node = Node('moonlight_detector')
cap = cv2.VideoCapture(0)
while rclpy.ok():
    ret, frame = cap.read()
    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        print("MOONLIGHT" if gray.mean() > 20 and gray.mean() < 100 else "DARK")
rclpy.shutdown()

import rclpy
import cv2
from rclpy.node import Node
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        self.create_timer(0.1, self.detect)

    def detect(self):
        ret, frame = self.cap.read()
        if ret:
            results = self.model(frame)
            cv2.imshow('Object Detection', results[0].plot())
            cv2.waitKey(1)

rclpy.init()
rclpy.spin(Detector())
rclpy.shutdown()

import rclpy
import cv2
from rclpy.node import Node
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('mobile_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        self.create_timer(0.1, self.detect)

    def detect(self):
        ret, frame = self.cap.read()
        if ret:
            result = self.model(frame)[0]
            for box in result.boxes:
                name = self.model.names[int(box.cls[0])]
                if name in ['person','car','bicycle','dog']:
                    print('Detected:', name)
            cv2.imshow('Mobile Detection', result.plot())
            cv2.waitKey(1)

rclpy.init()
rclpy.spin(Detector())
rclpy.shutdown()

import rclpy
from rclpy.node import Node
class Talker(Node):
    def __init__(self):
        super().__init__('talker')
        self.pub = self.create_publisher(String, 'topic', 10)
        self.timer = self.create_timer(1.0, self.publish)
    def publish(self):
        self.pub.publish(String(data='Hello ROS 2'))
rclpy.init()
rclpy.spin(Talker())

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.callback, 10)

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(frame)
        for r in results:
            for box in r.boxes:
                name = self.model.names[int(box.cls)]
                if name in ['person', 'car', 'dog', 'cat']:
                    self.get_logger().info(f'Detected: {name}')

rclpy.init()
node = Detector()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('detector')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        for r in self.model(img):
            for b in r.boxes:
                name = self.model.names[int(b.cls)]
                if name in ['person', 'car', 'dog', 'cat']:
                    self.get_logger().info(name)

rclpy.init()
node = Detector()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class Detector(Node):
    def __init__(self):
        super().__init__('detector')
        self.model = YOLO('yolov8n.pt')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        for r in self.model(img):
            for b in r.boxes:
                name = self.model.names[int(b.cls)]
                if name in ['person', 'car', 'dog']:
                    self.get_logger().info(name)

rclpy.init()
node = Detector()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        self.classes = ['person', 'car', 'bus', 'bicycle']

    def detect(self):
        ret, frame = self.cap.read()
        if ret:
            results = self.model(frame)
            for r in results:
                for box in r.boxes:
                    name = self.model.names[int(box.cls[0])]
                    if name in self.classes:
                        print("Detected:", name)
            cv2.imshow("Object Detection", results[0].plot())
            cv2.waitKey(1)

def main():
    rclpy.init()
    node = ObjectDetector()
    while rclpy.ok():
        node.detect()
    node.cap.release()
    rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class BusDetector(Node):
    def __init__(self):
        super().__init__('bus_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)

    def detect(self):
        ret, frame = self.cap.read()
        if ret:
            results = self.model(frame, classes=[5])
            cv2.imshow("Bus Detection", results[0].plot())
            cv2.waitKey(1)

def main():
    rclpy.init()
    node = BusDetector()
    while rclpy.ok():
        node.detect()
    node.cap.release()
    rclpy.shutdown()
import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class FlightDetector(Node):
    def __init__(self):
        super().__init__('flight_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)

    def detect(self):
        ret, frame = self.cap.read()
        if ret:
            results = self.model(frame, classes=[4])
            cv2.imshow("Airplane Detection", results[0].plot())
            cv2.waitKey(1)

def main():
    rclpy.init()
    node = FlightDetector()
    while rclpy.ok():
        node.detect()
    node.cap.release()
    rclpy.shutdown()

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class BookDetection(Node):
    def __init__(self):
        super().__init__('book_detection')
        self.model = YOLO('best.pt')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(img)
        for r in results:
            for box in r.boxes:
                self.get_logger().info("Book detected")

rclpy.init()
node = BookDetection()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class NotebookDetection(Node):
    def __init__(self):
        super().__init__('notebook_detection')
        self.model = YOLO('best.pt')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(img)
        for r in results:
            for box in r.boxes:
                if self.model.names[int(box.cls[0])] == 'notebook':
                    self.get_logger().info('Notebook Detected!')

rclpy.init()
node = NotebookDetection()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class BookDetect(Node):
    def __init__(self):
        super().__init__('book_detect')
        self.model = YOLO('best.pt')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

    def detect(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        for r in self.model(img):
            for box in r.boxes:
                name = self.model.names[int(box.cls[0])]
                if name in ['textbook', 'notebook', 'storybook', 'dictionary']:
                    self.get_logger().info(f'{name} detected')

rclpy.init()
node = BookDetect()
rclpy.spin(node)
rclpy.shutdown()
import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            results = self.model(frame)
            for box in results[0].boxes:
                name = self.model.names[int(box.cls[0])]
                if name in ['person', 'car', 'bicycle', 'dog']:
                    print("Detected:", name)

rclpy.init()
node = ObjectDetector()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

rclpy.init()
node = Node('mouse_detector')
model = YOLO('yolov8n.pt')
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    results = model(frame)
    for box in results[0].boxes:
        name = model.names[int(box.cls[0])]
        if name == 'mouse':
            print("Mouse Detected!")
    cv2.imshow("Mouse Detection", frame)
    if cv2.waitKey(1) == 27:
        break
cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

rclpy.init()
node = Node('keyboard_detector')
model = YOLO('best.pt')
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret: break
    results = model(frame)
    for box in results[0].boxes:
        if model.names[int(box.cls[0])] == 'keyboard':
            print("Keyboard Detected!")
    cv2.imshow("Keyboard Detection", frame)
    if cv2.waitKey(1) == 27: break

cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class ShipDetection(Node):
    def __init__(self):
        super().__init__('ship_detection')
        self.model = YOLO('best.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for b in r.boxes:
                    print("Ship:", self.model.names[int(b.cls)])
            cv2.imshow("Ship Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = ShipDetection()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class BuoyDetection(Node):
    def __init__(self):
        super().__init__('buoy_detection')
        self.model = YOLO('best.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for b in r.boxes:
                    print("Buoy:", self.model.names[int(b.cls)])
            cv2.imshow("Buoy Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = BuoyDetection()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class ObjectDetection(Node):
    def __init__(self):
        super().__init__('object_detection')
        self.model = YOLO('yolov8n.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for box in r.boxes:
                    if int(box.cls) in [0, 1, 2, 3]:
                        print(self.model.names[int(box.cls)])
            cv2.imshow("ROS2 Detection", frame)
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = ObjectDetection()
rclpy.spin(node)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

rclpy.init()
model = YOLO('best.pt')
cap = cv2.VideoCapture(0)
while rclpy.ok():
    ret, frame = cap.read()
    if ret:
        results = model(frame, conf=0.5)
        cv2.imshow("Cake Detection", results[0].plot())
        if cv2.waitKey(1) == ord('q'): break
cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

rclpy.init()
model = YOLO('best.pt')
cap = cv2.VideoCapture(0)
while rclpy.ok():
    ret, frame = cap.read()
    if ret:
        results = model(frame, conf=0.5)
        cv2.imshow("Ice Cream Detection", results[0].plot())
        if cv2.waitKey(1) == ord('q'): break
cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()

import rclpy
from ultralytics import YOLO
import cv2

rclpy.init()
model = YOLO('best.pt')
cap = cv2.VideoCapture(0)
while rclpy.ok():
    ret, frame = cap.read()
    if ret:
        results = model(frame, conf=0.5)
        cv2.imshow("Chocolate Detection", results[0].plot())
        if cv2.waitKey(1) == ord('q'): break
cap.release()
cv2.destroyAllWindows()
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class MilkDetector(Node):
    def __init__(self):
        super().__init__('milk_detector')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class CurdDetector(Node):
    def __init__(self):
        super().__init__('curd_detector')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class GheeDetector(Node):
    def __init__(self):
        super().__init__('ghee_detector')
        self.bridge = CvBridge()
        self.create_subscription(Image, '/camera/image_raw', self.detect, 10)

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.get_logger().info("Object Detection Started")
        cap = cv2.VideoCapture(0)
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for box in r.boxes:
                    name = self.model.names[int(box.cls)]
                    if name in ['person', 'car', 'bicycle', 'dog']:
                        self.get_logger().info(f"Detected: {name}")
            cv2.imshow("Detection", frame)
            if cv2.waitKey(1) == 27: break
        cap.release()
        cv2.destroyAllWindows()

rclpy.init()
node = ObjectDetector()
rclpy.spin(node)
node.destroy_node()
rclpy.shutdown()
import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class FireDetector(Node):
    def __init__(self):
        super().__init__('fire_detector')
        self.model = YOLO('fire.pt')
        self.cap = cv2.VideoCapture(0)
        self.get_logger().info("Fire Detection Started")
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            for r in results:
                for box in r.boxes:
                    self.get_logger().warn("FIRE DETECTED!")
            cv2.imshow("Fire Detection", frame)
            if cv2.waitKey(1) == 27: break
        self.cap.release()
        cv2.destroyAllWindows()

rclpy.init()
node = FireDetector()
rclpy.spin(node)
rclpy.shutdown()

import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class RoadDetector(Node):
    def __init__(self):
        super().__init__('road_detector')
        self.model = YOLO('road.pt')
        self.cap = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cap.read()
            if not ret: break
            results = self.model(frame)
            cv2.imshow("Road Detection", results[0].plot())
            if cv2.waitKey(1) == 27: break
        self.cap.release()

rclpy.init()
node = RoadDetector()
rclpy.spin(node)
rclpy.shutdown()


import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class Detector(Node):
    def __init__(self):
        super().__init__('object_detector')
        self.model = YOLO('yolov8n.pt')
        self.cam = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cam.read()
            if not ret: break
            results = self.model(frame)
            for box in results[0].boxes:
                name = self.model.names[int(box.cls[0])]
                if name in ['person', 'car', 'bottle', 'tv']:
                    print("Detected:", name)
            cv2.imshow("Detection", results[0].plot())
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = Detector()
rclpy.spin(node)


import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class SpeakerDetector(Node):
    def __init__(self):
        super().__init__('speaker_detector')
        self.model = YOLO('yolov8n.pt')
        self.cam = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cam.read()
            if not ret:
                break
            results = self.model(frame)
            for box in results[0].boxes:
                name = self.model.names[int(box.cls[0])]
                if name == 'speaker':
                    self.get_logger().info("Bluetooth Speaker Detected")
            cv2.imshow("Speaker Detection", results[0].plot())
            if cv2.waitKey(1) == 27:
                break

rclpy.init()
node = SpeakerDetector()
rclpy.spin(node)


import rclpy
from rclpy.node import Node
from ultralytics import YOLO
import cv2

class HeadphoneDetector(Node):
    def __init__(self):
        super().__init__('headphone_detector')
        self.model = YOLO('headphones.pt')
        self.cam = cv2.VideoCapture(0)
        while True:
            ret, frame = self.cam.read()
            if not ret: break
            results = self.model(frame)
            for box in results[0].boxes:
                self.get_logger().info("Headphones Detected")
            cv2.imshow("Headphones", results[0].plot())
            if cv2.waitKey(1) == 27: break

rclpy.init()
node = HeadphoneDetector()
rclpy.spin(node)

