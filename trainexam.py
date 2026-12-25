class Mobile:
    def __init__(self, mark, brand, color):
        self.mark = mark
        self.brand = brand
        self.color = color

    def show_color(self):
        print("your phone color is:", self.color)


mob_info = Mobile("S25", "Samsung", "black")

print(mob_info.mark)
print(mob_info.color)


class mobile(Mobile):
    def __init__(self, mark, brand, color,os,mp,ph_num):
        super().__init__(mark, brand, color)
        self._os = os
        self.mp = mp
        self.ph_num = ph_num
    def show_info(self):
        print("Mark:",self.mark)
        print("Os:",self._os)
        print("Brand:",self.brand)

    def show_camera_info(self):
        print("picture taken by camera successfully :",self.mp)

    def show_color(self):
        super().show_color()

    def incomming_call(self):
        print("incomming call")
        print("Phone number :",self.ph_num)
        print("This number is calling")



mobile_info = mobile("S25","Samsung","Red","Android","250MP","0914-251-4806")
mobile_info.os = "Apple"
mobile_info.show_camera_info()
mobile_info.show_info()
mobile_info.show_color()
mob_info.show_color()
mobile_info.incomming_call()
print(mobile_info._os)
print("Hello word")
a = 20
b = 40
print(a*b)
print("mu second push to GitHub")
print("Image style is enable")
print(10*a)
print("stash test")
print("My name is hossein")