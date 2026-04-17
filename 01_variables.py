print(type(10))
type(1.1)
s = "Hello"
type(s)

print(5**2)
print("Hello" + "World")
# print('Hello' - 'World')
# print('Hello' * 'World')
print("Hello " * 2)

num = 9
# print(num + 5)

num **= 2
print(num)  # 81
num /= 3
print(num)  # 27
num //= 3
print(num)  # 9
num %= 3
print(num)  # 0

print(5 > 6)
print("aaa" == "bbb")

print(True and True)
print(True or False)
print(not False)
print(5 > 6 and True)
print(5 > 6 or True)

name = "Nana"
age = 20
print(name, age)
print("이름은", name, "나이는", age)  # 자동 스페이스!!!!
print("이름은 " + name + "나이는 " + str(age))

str1 = "{}".format(10)
print(str1)

str2 = "{}과 {}".format(10, 20)
print(str2)

num1 = 40
num2 = 50
str3 = "{}X{}={}".format(num1, num2, num1 * num2)
print(str3)

str4 = "이름은 {} 나이는 {}".format(name, age)
str5 = "이름은 {0} 나이는 {1}".format(name, age)
str6 = "이름은 {1} 나이는 {0}".format(age, name)
str7 = "이름은 {:s} 나이는 {:d}".format(name, age)
print(str4)
print(str5)
print(str6)
print(str7)

print("pi = {:f}".format(4.123123))
print("pi = {:10f}".format(4.123123))
print("pi = {:5.2f}".format(4.123123))
print("pi = {:.2f}".format(4.123123))
print("pi = {:06.2f}".format(4.123123))

print("이름은 %s 나이는 %d" % (name, age))
print("이름은 %s 나이는 %5d" % (name, age))
print("이름은 %s 나이는 %05d" % (name, age))
print("pi = %f" % 3.141592)
print("pi = %5.2f" % 3.141592)
print("pi = %.2f" % 3.141592)
