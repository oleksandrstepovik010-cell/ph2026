class Device:
    def power_on(self):
        print("POwer On!")


class Phone(Device):
    model = "" 

    def call(self):
        print(f"{self.model} calling!!!")
    
    
    def power_on(self):
        super().power_on()
        print("Srarting IOS")



    


class Notebook(Device):
    def work(self):
        print("Workimg!")

    def power_on(self):
        super().power_on()
        print("Starting Bios")



phone1 = Phone()

phone1.model = "Iphone 18 pro 1Tb"
phone1.power_on()
phone1.call()


notebook1 = Notebook()
notebook1.power_on()
notebook1.work()