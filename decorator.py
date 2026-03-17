"""Static Method"""
# class Math:
#     @staticmethod
#     def summation(a, b):
#         return a + b
    
# print(Math.summation(20, 10))

"""Class Method"""
# class Bank:
#     username = str()
#     saldo = int()
#     is_active = bool()

#     def __init__(self, username, saldo):
#         self.username = username
#         self.saldo = saldo
    
#     @classmethod
#     def enable(cls, username, saldo):
#         result = cls(username, saldo)
#         result.is_active = True
#         return result
    
#     @classmethod
#     def desable(cls, username, saldo):
#         result = cls(username, saldo)
#         result.is_active = False
#         return result
    
# user_1 = Bank.enable("Ahmad", 150000)
# print(user_1.username, user_1.saldo, user_1.is_active)
# # Output is : Ahmad 150000 True | because in user_1 we use enable method

# user_2 = Bank.desable("Andika", 250000)
# print(user_2.username, user_2.saldo, user_2.is_active)
# # Output is : Andika 250000 False | because in user_2 we use desable method

"""Property Decorator"""
# class Username:
#     _name = ""

#     @property
#     def name(self):
#         return self._name
    
#     @name.setter
#     def name(self, name):
#         if name == "":
#             raise "Name Cannot Empty"
#         self._name = name

# user_1 = Username()
# user_1.name = "Andika"
# print(user_1.name) # Output is "Andika", because we declarated name with "Andika"

# user_2 = Username()
# user_2.name = ""
# print(user_2.name) # Output is (raise "Name Cannot Empty"), because name is empty