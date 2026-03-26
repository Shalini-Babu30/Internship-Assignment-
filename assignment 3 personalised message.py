name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")
if age < 13:
    category = "child"
elif age < 20:
    category = "teenager"
elif age < 60:
    category = "adult"
else:
    category = "senior citizen"
print("Personalized Message".center(70))
print(f"Hello {name}! You are {category}.")
print(f"You are {age}year's old, You enjoy {hobby},it is a great choice!")
