"""
    INHERITANCE
"""
# class Vehicle:
#     def __init__(self, merk, name, specialist):
#         self.__merk = merk
#         self.__name = name
#         self.__specialist = specialist

#     @property
#     def merk(self):
#         return self.__merk
#     @property
#     def specialist(self):
#         return f"Merk {self.__merk}, dengan Nama \"{self.__name}\" khusus untuk {self.__specialist}"


"""Bicycles"""
# class Bicycles(Vehicle):
#     def __init__(self, merk, name, specialist, type):
#         super().__init__(merk, name, specialist)
#         self.__type = type
#     @property
#     def type(self):
#         return f"Bicycle {self.merk} with Type : {self.__type}"  # ✅ self.merk


# canyon = Bicycles("Canyon", "grizl", "Race", "Fixie")
# print(canyon.type) # Bicycle Canyon with Type : Fixie
# print(canyon.specialist) # Merk Canyon, dengan Nama "grizl" khusus untuk Race

"""Cars"""
# class Supra(Vehicle):
#     pass
#     #? We can add items, but thats optional

# mk5 = Supra("Honda", "Supra MK5", "Race")
# print(mk5.specialist)
# civic = Supra("Honda", "civic", "Daily")
# print(civic.specialist)

"""
    MULTIPLY
    INHERITANCE
    ! Tidak di rekomendasikan
"""


class name:
    def name(self):
        return "Hello John"


class id:
    def id(self):
        return 1


"""user 1"""


class user_1(name, id):
    pass


user = user_1()
print(user.name())  # Hello John
print(user.id())  # 1

"""
    ? Checking
"""
print(isinstance(user, user_1))  # true
print(isinstance(user, name))  # True
print(isinstance(user, id))  # True
