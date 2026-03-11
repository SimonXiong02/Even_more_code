def greet():
    print("Hello")
    print("how do you do?")
    print("Isn't the weather nice?")

# greet()

# Functions that allows for inputs

def greet_with_name(name):
    print(f"Hello {name}")
    print(f"How do you do {name}?")

# greet_with_name("Noob")

def greet_with(name, location):
    print(f"Hello {name}")
    print(f"What is it like in {location}")

# greet_with("Pro", "hahaha")

greet_with(name="Noob", location="London")