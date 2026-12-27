class grandfather:
    def __init__ (self,eye_color,hair_color):
        self.eye_color = eye_color
        self.hair_color= hair_color

    def show_traits_1(self):
        print("eye color ",self.eye_color)
        print("hair color ",self.hair_color)

class child(grandfather):   

    def __init__(self,name,age,face,eye_color,hair_color):
        self.name = name
        self.age = age
        self.face = face
        super().__init__(eye_color,hair_color)

    def show_traits_2(self):
        print("name:",self.name)
        print("age:",self.age)
        print("face",self.face)
        super().show_traits_1()

    def hobby(self,hobby):
        print(self.name,"loves",hobby)


c5 = child("mehul",12,"mid - brown","black","black")

c5.show_traits_2()
c5.hobby("coding")