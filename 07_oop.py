class Person:
    def hello(self):
        print("hello")


person = Person()
person.hello()
person1 = Person()
person1.hello()


class PersonA:
    def hello(self, name):
        print("hello", name)


personA1 = PersonA()
personA1.hello("Nara")
personA2 = PersonA()
personA2.hello("Sarang")


class PersonB:
    def __init__(self):
        self.hi = "Hello"

    def hello(self):
        print(self.hi)


personB1 = PersonB()  # 메모리 할당
personB1.hello()  # personB1 이 self 로 넘어간다
print(personB1.hi)


class PersonC:
    def __init__(self, n, a):
        self.name = n
        self.age = a

    def hello(self):
        print("Hello {}".format(self.name))
        print("당신은 {}살 입니다.".format(self.age))


personC1 = PersonC("Babara", 15)
personC1.hello()


class Student:
    def __init__(self, year, class_name, name):
        self.year = year
        self.class_name = class_name
        self.name = name

    def introduce(self):
        print("{}학년 {}반 {}입니다.".format(self.year, self.class_name, self.name))


student1 = Student(3, "Pink", "Violet")
student1.introduce()


class PersonD:
    def __init__(self, name, age):
        self.name = name
        if 0 <= age <= 100:
            self.__age = age
        else:
            self.__age = 0

    def hello(self):
        print("Hello {}".format(self.name))
        print("your age is {}".format(self.__age))

    def inc_age(self):
        self.__age += 1

    def info_age(self):
        print(self.__age)


personD1 = PersonD("kaki", 15)
personD1.hello()
personD1.inc_age()
personD1.info_age()


# static method
class Math:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b


print(Math.add(4, 5))
print(Math.sub(4, 5))


# quiz
class Rectangle:
    def __init__(self, w, h):
        self.w = int(w)
        self.h = int(h)

    def area(self):
        return self.w * self.h

    def doubleArea(self):
        return self.area() * 2


rec = Rectangle(10, 20)
print(rec.area())
print(rec.doubleArea())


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


car = Car(100, 4, 4)
car.speed_up()
car.info()


class Truck(Car):
    def __init__(self, speed, wheels, seats, loadage):
        Car.__init__(self, speed, wheels, seats)
        self.loadage = loadage

    def load(self):
        self.loadage += 10
        print("load, total {}".format(self.loadage))

    def unload(self):
        self.loadage -= 10
        print("unload, total {}".format(self.loadage))

    def info(self):
        print(self.speed, self.wheels, self.seats, self.loadage)


truck = Truck(100, 4, 4, 50)
truck.load()
truck.unload()
truck.info()
