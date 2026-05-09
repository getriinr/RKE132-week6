import random

shopping_list = ["wine", "apples", "bread", "wine", "eggs", "milk", "wine", "butter"]

#len()
#print(f"We have {len(shopping_list)} items on the list.")

#append()
#shopping_list.append(["cheese", "sugar", "baking powder"])

#extend()
""" shopping_list.extend(["cheese", "sugar", "baking powder"]) """

#remove()
""" shopping_list.remove("wine") """

""" for item in shopping_list.copy():
    if item == "wine":
        shopping_list.remove(item) """

#count()
""" n = shopping_list.count("wine")

print(f"There are {n} bottles of wine on the list.")
print(shopping_list) """

#index()
""" apple_index = shopping_list.index("apples")
shopping_list[apple_index] = "bananas" """

#item in
""" found = " soy milk" in shopping_list """

""" for item in shopping_list:
    if item == " soy milk":
        found = True
        break """

""" if found:
    print("Soy milk is already on the list.")
else:
    print("There is no soy milk on the list.") """


""" print(f"We have {len(shopping_list)} items on the list.")

for item in shopping_list:
    print(item) """

#sort reverse
""" shopping_list.sort(reverse=True)

print(shopping_list) """

#random

random_item  = random.choice(shopping_list)
print(random_item)