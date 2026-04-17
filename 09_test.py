def devide(a, b):
    return a // b, a % b


print(devide(15, 4))
num1, num2 = devide(15, 4)
print(num1, num2)

dan_str = input("몇단 출력할까요? 전체를 출력하려면 0을 입력하세요.")


def gugudan(dan):
    if dan == 0:
        for i in range(2, 10):
            print("== {} dan ==".format(i))
            for j in range(1, 10):
                print("{} x {} = {}".format(i, j, i * j))
    else:
        for i in range(1, 10):
            print("{} x {} = {}".format(dan, i, dan * i))


class Student:
    def __init__(self, year, class_name, name):
        self.year = year
        self.class_name = class_name
        self.name = name

    def introduce(self):
        print("{}학년 {}반 {} 입니다".format(self.year, self.class_name, self.name))


gugudan(int(dan_str))

student = Student(1, "yellow", "Rich")
student.introduce()


class Rectangle:
    def __init__(self, w, h):
        self.weight = w
        self.height = h

    def area(self):
        return self.weight * self.height

    def double(self):
        self.weight *= 2
        self.height *= 2
        return self.weight, self.height


rec = Rectangle(10, 20)
print(rec.area())
print(rec.double())


class Vehicle:
    def __init__(self, speed):
        self.speed = speed

    def speed_up(self):
        self.speed += 10

    def speed_dn(self):
        self.speed -= 10


class Car(Vehicle):
    def __init__(self, speed, wheels, seats):
        Vehicle.__init__(self, speed)
        self.wheels = wheels
        self.seats = seats

    def info(self):
        print(self.speed, self.wheels, self.seats)


class Truck(Car):
    def __init__(self, speed, wheels, seats, loadage):
        Car.__init__(self, speed, wheels, seats)
        self.loadage = loadage

    def load(self):
        self.loadage += 10
        print(self.loadage)

    def unload(self):
        self.loadage -= 10
        print(self.loadage)

    def info(self):
        print(self.speed, self.wheels, self.seats, self.loadage)


truck = Truck(100, 4, 2, 100)
truck.load()
truck.load()
truck.load()
truck.unload()
truck.speed_up()
truck.speed_up()
truck.info()
