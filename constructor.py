"""Constructor Function"""
# class Students:
#     name = str()
#     age = int()

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# student1 = Students("Jack", 15)
# print(student1.name) # output is "Jack", because we declarated "Jack" in Class Students
# print(student1.age) # output is 15, because we declarated 15 in Class Students

"""Constructor dengan Validation"""
# class Bank:
#     username = str()
#     saldo = int()

#     def __init__(self, username, saldo = int()):
#         if saldo < 0:
#             raise ValueError("Saldo Tidak valid")
#         else:
#             self.username = username
#             self.saldo = saldo

# # user1 = Bank("Jack Hanma", -100000) # Akan terdapat pesan seperti ini: "ValueError: Saldo Tidak valid", dan program akan terhenti di syntax ini karena Error
# user2 = Bank("Jack Hanma", 100000) #akan Success

"""Method __str__()"""
# class SayHi:
#     name = str()
#     def __init__(self, name):
#         self.name = name

#     def __str__(self):
#         return f"Hello {self.name}"

# user_1 = SayHi("Antony")
# print(user_1) # OUtput "Hello Antony"

"""Object Comparison"""
# class Data:
#     name = str()
#     nisn = int()

#     def __init__(self, name, nisn):
#         self.name = name
#         self.nisn = nisn

#     def __eq__(self, value):
#         return self.name == value.name and self.nisn == value.nisn

# data_1 = Data("Andika", 123456)
# data_2 = Data("Andika", 123456)
# print(data_1 == data_2) # Output is True, because data_1 and data_2, have a same value

# data_1 = Data("Jack", 133456)
# data_2 = Data("Andika", 123456)
# print(data_1 == data_2) # Output is False, because data_1 and data_2, not have a same value

"""Less Than"""
# class Number:
#     number = int()

#     def __init__(self, number):
#         self.number = number

#     def __lt__(self, other):
#         return self.number < other.number


# n_1 = Number(10)
# n_2 = Number(5)
# print(n_1 < n_2)  # Output is False, because n_1 is not less than n_2
# print(n_2 < n_1)  # Output is True, because n_2 is less than n_1

"""Greater Than"""
# class Number:
#     number = int()

#     def __init__(self, number):
#         self.number = number

#     def __gt__(self, other):
#         return self.number > other.number


# n_1 = Number(10)
# n_2 = Number(5)
# print(n_1 > n_2)  # Output is True, because n_1 is greater than n_2
# print(n_2 > n_1)  # Output is False, because n_1 is not greater than n_2

"""Less Than and Equals"""
# class Number:
#     number = int()

#     def __init__(self, number):
#         self.number = number

#     def __le__(self, other):
#         return self.number <= other.number


# n_1 = Number(10)
# n_2 = Number(5)
# n_3 = Number(5)
# print(n_1 <= n_2)  # Output is False, because n_1 is not Less than n_2
# print(n_2 <= n_1)  # Output is True, because n_2 is Less than n_1
# print(n_2 <= n_3)  # Output is True, because n_2 is equals n_3

"""Greater Than and Equals"""
class Number:
    number = int()

    def __init__(self, number):
        self.number = number

    def __ge__(self, other):
        return self.number >= other.number


n_1 = Number(10)
n_2 = Number(5)
n_3 = Number(5)
print(n_1 >= n_2)  # Output is True, because n_1 is Greater than n_2
print(n_2 >= n_1)  # Output is False, because n_2 is not Greater than n_1
print(n_2 >= n_3)  # Output is True, because n_2 is equals n_3
