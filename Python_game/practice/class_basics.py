class Dog():
    """A class to represent a general dog"""

    def __init__(self, my_name, my_gender, my_age):
        self.name = my_name
        self.gender = my_gender
        self.age = my_age

    def eat(self):
        if self.gender == "male":
            print("Here " + self.name + "! Good ! Eat up.")
        else:
            print("Here " + self.name + "! Good ")

    def bark(self, is_load):
        """Get the dog to speak"""
        if is_load:
            print("WOOF WOOF WOOF WOOF")
        else:
            print("woof ... ")

    def compute_age(self):
        """Compute the age in dog years"""
        dog_years = self.age*7
        print(self.name + " is " + str(dog_years) + " years old in dog years.")

# Create two dog objects
dog_1 = Dog("Spot", "male", 3)
dog_2 = Dog("Kady", "female", 12)

#Access attributes of each individual object
print(dog_1.name)
print(dog_2.gender)
dog_1.name = "Spotty Dogy"
print(dog_1.name)
print()