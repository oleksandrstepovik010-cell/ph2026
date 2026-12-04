# class Device:
#     def power_on(self):
#         print("POwer On!")


# class Phone(Device):
#     model = "" 

#     def call(self):
#         print(f"{self.model} calling!!!")
    
    
#     def power_on(self):
#         super().power_on()
#         print("Srarting IOS")



    


# class Notebook(Device):
#     def work(self):
#         print("Workimg!")

#     def power_on(self):
#         super().power_on()
#         print("Starting Bios")



# phone1 = Phone()

# phone1.model = "Iphone 18 pro 1Tb"
# phone1.power_on()
# phone1.call()


# notebook1 = Notebook()
# notebook1.power_on()
# notebook1.work()
# a = isinstance
# print(isinstance(a , isinstance))


class User:
    __email = ""
    __password = ""

    def login(self, login, password):
        if login == self.__email and password == self.__password:
            print("Welcome")
        else:
            print("Incorrect login or password")

    def change_email(self, new_email):
        self.__email = new_email

    def change_password(self, new_password):
        self.__password = new_password

user1 = User()
user1.change_email("123@gmail.com")
user1.change_password("qwerty12345")

user1.login("123@gmail.com", "qwerty12345")

# user1.email = "      "