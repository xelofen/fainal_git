class mobile:
    def __init__(self,color,mode,brand):
        self.color = color
        self.mode = mode
        self.brand = brand

mobile_info = mobile("Black","s25","Samsung")
print(mobile_info.mode)

class Mmobile(mobile):
    def __init__(self, color, mode, brand, px, os):
        super().__init__(color, mode, brand)
        self.px = px
        self.os = os
        def camera(self):
            self.camera = camera
mobile_info1 = Mmobile("Red","s26","Samsung","150px","Android")
print(mobile_info1.os)

for i in range(1000,2000,100):
    print(i)

class mobile1:
    def show_info(self,color,brand,mode):
        print("color",self.color)
        print("brand:",self.brand)
        print("mode:",self.mode)

my_mobile = mobile1("black","Samsung","S26")
my_mobile.show_info()

class mobile:
    def __init__(self,color,mode,brand):
        self.color = color
        self.mode = mode
        self.brand = brand
        self.satus = "On"

    def incomming_call(self,phone_number):
        print("incomming call")
        print("number",phone_number)
        print("This number is calling")
        

mob_info = mobile("Black","S25","Samsung")
mob_info.incomming_call("0914-251-4806")
print(mob_info.satus)
