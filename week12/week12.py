# list1 = [1, 2, 3, 4]
# list2 = ["Red", "Green", "Black"]
# list3 = list1 + list2
# print(list3)



# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
# for num in list_a:
#     if num in list_b:
#         print(num)
#     continue


# list = [1, 2, 3, 2, 1]
# if list == list[::-1]:
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# def second_largest(lst):
#      max_num = max(lst)
#      newlst = []
#      for i in range(len(lst)):
#          if lst[i] == max_num:
#              lst.pop(i)
#              newlst.extend(lst)
#              return max(newlst)
#
# print(second_largest([1,2,3,4, 8, 5,6,7 ,9]))


# def filter_range(lst):
#     new_lst = []
#     for i in range(len(lst)):
#         if lst[i] >= 10 and lst[i] <= 50:
#             new_lst.append(lst[i])
#     return new_lst
# lst = [1, 5, 14, 32, 25, 49, 51, 9]
# print(filter_range(lst))


# def interleaveString(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
# print(interleaveString("CAT", "DOG"))


# def factorial(n):
#     factorial = 1
#     for i in range(1, n+1):
#         factorial *= i
#     return factorial
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
#
# print(isStrong(145))


# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed += 1
#     else:
#         failed += 1
#     total += score
#     count += 1
#     score = int(input("Enter score: "))
#
# print("Passed: ", passed)
# print("Failed: ", failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("Average: ", total/count)


