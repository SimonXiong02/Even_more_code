# programming_dictionary = {
    # "Bug": "An error in a program that prevents the program from running as expected.",
    # "Function": "A piece of code that you can easily call over and over again.",
    # "Loop": "The action of doing something over and over again."
# }

# print(programming_dictionary["Function"])

# programming_dictionary["Loop"] = "The action of doing something over and over again."
# print(programming_dictionary)

# empty_dictionarty = {}


# programming_dictionary = {}
# print(programming_dictionary)

# programming_dictionary["Bug"] = "An error in a program that prevents the program from running as expected."

# print(programming_dictionary["Bug"])

# for key in programming_dictionary:
#     print(key)
#     print(programming_dictionary[key])

capitals = {
    "France": "Paris",
    "Germany": "Berlin"
}

# travel_fog = {
#     "France": ["Paris", "Lille", "Dijin"],
#     "Germany": ["Stuttgart", "Berlin"]
# }


print(travel_fog["France"][1])

nested_list = ["A", "B", ["C", "D"]]
print(nested_list[2][1])

travel_fog = {
    "France": {
        "num_times_visited": 8,
        "cities_visited": ["Paris", "Lille", "Dijion"]
    },
    "Germany": {
        "cities_visited": ["Stuttgart", "Berlin"],
        "total_visited": 5
    }
}

print(travel_fog["Germany"]["cities_visited"][2])