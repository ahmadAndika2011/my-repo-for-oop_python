class BankAccount:
    __username = ""
    __saldo = 0

    def __init__(self, username):
        self.__username = username
    
    @property #* See Username
    def view_username(self):
        return self.__username
    
    @property #* See Saldo
    def view_saldo(self):
        return self.__saldo
    
    def top_up(self, saldo_top_up):
        self.__saldo += saldo_top_up
    
    def take_saldo(self, saldo_take):
        if saldo_take > self.__saldo:
            raise "Saldo Tidak Cukup!!!"
        else:
            self.__saldo -= saldo_take

user_1 = BankAccount("Andika")
print(user_1.view_username)
print(user_1.view_saldo) # Saldo still zero
user_1.top_up(150000) # Top up saldo as many 150.000
print(user_1.view_saldo) # Saldo now is 150000
# user_1.take_saldo(200000) #! Error, because take saldo greater than saldo in bank
user_1.take_saldo(50000) # Take saldo as many 50.000
print(user_1.view_saldo) # Saldo is 100.000 because we take saldo as many 50.000
