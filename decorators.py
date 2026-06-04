"""Write 3 custom decorators (timer, logger, auth_required)"""
import time

#logger decorator
def logger(func):
    def wrapper():
        print("starting function")
        func()
        print("ending function")
    return wrapper

#timer decorator
def timer(func):
    def wrapper():
        start=time.time()
        func()
        end=time.time()
        print("Time taken:",round(end-start,2),"seconds")
    return wrapper

#auth decorator
def auth_required(func):
    def wrapper():
        password=input("Enter password:")
        if password=="admin":
            func()
        else:
            print("access denied")
    return wrapper

@logger
def greet():
    print("Helloo")

@timer
def task():
   print("Performing a task..") 
   time.sleep(2)

@auth_required
def dashboard():
    print("Welcome to the dashboard!")

greet()
print()

task()
print()

dashboard()

