
from functools import wraps

def myDecorator(func):
    @wraps(func)
    def wrapper():
        print("Before functions runs")
        func()
        print("After functions runs")
    return wrapper

@myDecorator
def greet():
    print("Welcome!")
greet()