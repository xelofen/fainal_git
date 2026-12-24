class mobile:
    def __init__(self,camera,color,brand,mode):
        self.camera = camera
        self.color = color
        self.brand = brand
        self.mode = mode

    def take_picture(self):
        print("picture take successfully by camera:",self.camera)

    def show_brand(self):
        print("your phone brand is:",self.brand)

mobile_info = mobile("250MP","Black","Samsung","S25 Ultra")
mobile_info.take_picture()
mobile_info.show_brand()

class smart_mobile(mobile):

    def __init__(self, camera, color, brand, mode,os,battery):
        super().__init__(camera, color, brand, mode)
        self.os = os
        self._battery = battery
    def show_brand(self):
        super().show_brand()
        print("your mobile Os is:",self.os)
        print("your mobile color is:",self.color)
mob_info = smart_mobile("320MP","Red","Apple","15 pro max","Android","100")
mob_info.battery = 120
mob_info.show_brand()
print(mob_info.battery)
class student:
    def __init__(self):
        self._battery = 100
        self.__password = 1234
    def show_password(self):
        print(self.__password)
mo = student()
mo.battery = 120
print(mo._battery)
mo.show_password()


