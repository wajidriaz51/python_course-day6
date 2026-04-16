# # # #common functions for string manipulation
# # # #length of string
# # # #min
# # # #max
# # # #sorting
# # # o = 'Sweden'
# # # print(len(o))
# # # print(min(o))
# # # print(max(o))
# # # print(sorted(reversed(o)))
# # #capalize,title,upper,lower
# # s = 'sweden'
# # print(s.capitalize())
# # print(s.title())
# # print(s.upper())
# # print(s.lower())
# #count,find,replace
# s = 'Sweden is a country in Europe. Sweden is known for its beautiful landscapes.'
# print(s.count('a'))
# print(s.find("x"))
# print(s.replace('Sweden', 'Finland'))
#endswith,startswith
# f = 'finland'
# print(f.endswith('land'))
# print(f.startswith('fin'))
#format
# user_name = str(input("Enter your username: "))
# password = int(input("Enter your password: "))
# print('Username: {}, Password: {}'.format(user_name, password))

# student_name = str(input("Enter your name: "))
# student_age = int(input("Enter your age: "))
# student_class = str(input("Enter your class: "))
# student_weight = float(input("Enter your weight: "))
# print('Name: {}, Age: {}, Class: {}, Weight: {}'.format(student_name, student_age, student_class, student_weight))

#split,join
# pm = "how is the prime minister of sweden"
# # print(pm.split())
# string = "I love sweden"
# print(string.split())
# words = ['I', 'love', 'sweden']
# print(' '.join(words))
# count = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
# print("".join(count))
#strip
# s = "   Hello, World!   "
# print(s.strip())