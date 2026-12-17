### 1
# balance= 20000
# fare = 3400
# trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]
# spent = 0
# count = 0
# for trip in trips:
#     if  balance < fare:
#         print("Warning!!! Not enough balance. ")
#         break
#     balance -= fare
#     spent += fare
#     count += 1
#
#     print(f"{trip}: -{fare}, balance {balance}" )
# print(f"end of day. Trips: {count}, spent: {spent} so`m")
from traceback import print_tb

### 2
# scores = [78, 45, 92, 61, 38, 85, 70]
# mark = 60
# students_passed = 0
# students_failed = 0
# highest_score = 0
# average = 0
# total = 0
#
# for mark in scores:
#     if mark >= 60:
#         students_passed += 1
#     else:
#         students_failed += 1
#     if mark > highest_score:
#         highest_score = mark
#     total += mark
#     average = total / len(scores)
# print(f"Passed: {students_passed}, Failed: {students_failed}")
# print(f"Highest score: {highest_score}")
# print(f"Average: {average:.1f}")

###3
# products = ["tomatoes", "beef", "rice", "bread", "apples"]
# prices = [12000, 95000, 18000, 4000, 15000]
#
# total = 0
# expensive = 0
# most_expensive = ""
#
# for product, price in zip(products, prices):
#     print(f"{product} - {price}")
#     total += price
#
#     if price > expensive:
#         expensive = price
#         most_expensive = product
#
# print(f"Total: {total} so'm")
# print(f"Most expensive: {most_expensive}")
#
# cheap_products = []
#
# for product, price in zip(products, prices):
#     if price < 20000:
#         cheap_products.append(product)
#
# print("Under 20000:", ", ".join(cheap_products))


###4
# passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]
#
# for password in passwords:
#
#     if len(password) < 8:
#         print(f"{password} -> WEAK (shorter than 8)")
#
#     elif not any(char.isdigit() for char in password):
#         print(f"{password} -> WEAK (no digit)")
#
#     elif not any(char.isupper() for char in password):
#         print(f"{password} -> WEAK (no uppercase letter)")
#
#     else:
#         print(f"{password} -> STRONG")

###5
# temps = [-2, 1, 4, 3, -1, 0, 5]
#
# warmest = temps[0]
# coldest = temps[0]
#
# warmest_day = 1
# coldest_day = 1
#
# below_zero = 0
# above_zero = []
#
# for i in range(len(temps)):
#     temp = temps[i]
#
#     if temp > warmest:
#         warmest = temp
#         warmest_day = i + 1
#
#     if temp < coldest:
#         coldest = temp
#         coldest_day = i + 1
#
#     if temp < 0:
#         below_zero += 1
#
#     if temp > 0:
#         above_zero.append(temp)
#
# print(f"Warmest: day {warmest_day} ({warmest}°C)")
# print(f"Coldest: day {coldest_day} ({coldest}°C)")
# print(f"Days below zero: {below_zero}")
# print(f"Above zero: {above_zero}")

###6
# contacts = {
#     "Aziz": "+998901112233",
#     "Malika": "+998935554411"
# }
#
# def add_contact(name, number):
#     contacts[name] = number
#     print(f"Added: {name}")
#
# def find_contact(name):
#     if name in contacts:
#         print(f"{name}: {contacts[name]}")
#     else:
#         print(f"{name}: Not found")
#
# def show_all():
#     print(f"--- All contacts ({len(contacts)}) ---")
#     for name, number in contacts.items():
#         print(f"{name}: {number}")
#
#
# add_contact("Dilshod", "+998977778899")
# find_contact("Malika")
# find_contact("Javlon")
# show_all()

#
# def double(x):
#     return x * 2
# print(double(5))

# double  = lambda x: x *2
# print(double(5))

# full_name = lambda first, last: first + "" +last
# print(full_name("Azizbek", " Xolmatov"))
#
# b = lambda n: "even" if n % 2 == 0 else None
#
# print(b(15))
#
# products = [("pen", 3000), ("book", 450000), ("bag" , 120000)]
# sorted_pro= sorted(products, key=lambda  y: y[1])
# print(sorted_pro)
# words = ["apple", "fig", "banana", "kiwi"]
# a = sorted(words, key=lambda x: x[-1])
# print(a)

temps = [-5, 12, 30, -1, 22]
pos = list(filter(lambda x: x > 0, temps))
print(pos)
celsius = [0,20,100]
fah = list(map(lambda c: c * 9/5 +32, celsius))
print(fah)