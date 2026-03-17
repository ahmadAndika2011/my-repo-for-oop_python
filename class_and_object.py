class Mahasiswa:
    pass

"""Take Class"""
# mhs1 = Mahasiswa()
# print(mhs1)
# print(type(mhs1)) # Output is <class '__main__.Mahasiswa'>, because __main__ of mhs1 is "Mahasiswa"

"""Instance Atributes"""
# mhs1 = Mahasiswa()
# mhs1.name = "Ahmed"
# print(mhs1.name) # Output is "Ahmed", because we declarated value in name is "Ahmed"

# mhs2 = Mahasiswa()
# print(mhs2.name) # Output is Error, because mhs2 not have attributes name

"""Class Attributes"""
# class Users:
#     id = int()
#     name = str()

# user1 = Users()
# print(user1.id) # Output is 0, because we Not declarated user1.id
# print(user1.name) # Output is "", because we Not declarated user1.name

# user2 = Users()
# user2.id = 2
# user2.name = "Jack"
# print(user2.id) # Output is @, because we declarated user1.id
# print(user2.name) # Output is "Jack", because declarated user1.name

"""Method in Class"""
class Users:
    name = str()
    # We must put self parameter in front
    def say_hello(self, your_name):
        return f"Whassup {your_name}, my name is {self.name}"
    
user_1 = Users()
user_1.name = "Jack"
print(user_1.say_hello("Ahmad")) # Output is "Whassup Ahmad, my name is Jack", because we call name in self Users

user_2 = Users()
user_2.name = "Michael"
print(user_2.say_hello("Ahmad")) # Output is "Hello Michael", because we call name in self Users