# def divide(a, b):
#     try:
#         print("Program is starting")
#         result = a/b
#         print("The result is", result)
#     except ZeroDivisionError:
#         print("You can not make zero division")
#     print("Program is finished")
#
# divide(10, 4)
# divide(5, 0)


# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#                 if n > 0:
#                     return n
#                 else:
#                     print(n ,"is not a positive integer.")
#             except ValueError:
#                 print(text ,"is not an integer, please try again.")
#
# number = readposint()
# print("The number you entered is", number)


# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Hatalı ifade"
#     op =  parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             return a+b
#         elif op == "-":
#             return a-b
#         elif op == "*":
#             return a*b
#         elif op == "/":
#             return a/b
#         else:
#             return "Bilinmeyen işlem"
#
#     except ValueError:
#         return "Sayı Değil"
#     except ZeroDivisionError:
#         return "Sıfıra bölünemez"
#
# while True:
#     text = input("İşlem (çıkmak için q)")
#     if text == "q":
#         break
#     print(calculate(text))


# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Geçersiz indeks")
#     except ZeroDivisionError:
#         print("Sıfıra bölünemez")
#     else:
#         print("Sonuç:", result)
#     finally:
#         print("İşlem tamam")
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)


# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
# def totalCost(prices, cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity = int(cart[item])
#             total += quantity * prices[item] * quantity
#         except ValueError:
#             print("Invalid cart item")
#         except KeyError:
#             print("The key is not found")
#     return total
#print("Total cost is", totalCost(prices, cart))










