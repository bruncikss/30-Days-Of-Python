
# Day 2:
first_name = "Bruno"
last_name = "Strautmanis"
full_name = "Bruno Strautmanis"
country = "Latvia" city = "Engure"
age = 14 year = 2012
is_married = False
is_true = True
is_light_on = True

print(type(first_name))
print(len(first_name))
print(len(last_name))
# last_name is 2.2 times longer than first_name

num_one = 5
num_two = 4

total = num_one + num_two
diff = num_two - num_one
product = num_two * num_one
division = num_one / num_two
remainder = num_two % num_one
exp = num_two ** num_one
floor_div = num_two // num_one

circle_radius = input("Circle radius: ")
circle_area = "Circle area = " + str(int(circle_radius) ** 2 * 3.14)
circle_circumfarance = "Circle circumfarance = " + str(int(circle_radius) * 2)
print(circle_area)
print(circle_circumfarance)

user_first_name = input("First name: ")
user_last_name = input("Last name: ")
user_country = input("Country: ")
user_age = input("Age: ")

current_year = 2026
print("So you were born in " + str((current_year) - int(user_age)) + "?")

