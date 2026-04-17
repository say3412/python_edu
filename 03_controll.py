adult = 18
age = 20

if age < adult:
    print("under age")
    print("you can not come in")
else:
    print("welcom!")

score = 90
if score >= 90:
    result = "A"
elif score >= 80:
    result = "B"
elif score >= 70:
    result = "C"
elif score >= 60:
    result = "D"
else:
    result = "F"

print(result)

for i in range(10):
    print("Hello World!")

for i in range(1, 10):
    print("Hi World!")

for i in range(10, 0, -1):
    print("10")

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in list1:
    print(num)

fruits = ("apple", "banana", "pineapple")
for fruit in fruits:
    print(fruit)

tuple1 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
for num in tuple1:
    print(num)

str_count = input("how many?")
count = int(str_count)

for i in range(count):
    print("Hello World!!", i)

for i in range(3):
    for fruit in fruits:
        print(i, fruit)

# quiz 구구단
dan_str = input("몇 단을 출력 하시겠습니까?")
dan = int(dan_str)

for i in range(1, 10):
    print("%d x %d = %d" % (dan, i, dan * i))

print("==== 1st ============")
for i in range(1, 10):
    print("{} x {} = {}".format(dan, i, dan * i))

print("==== 2nd ============")
for i in range(1, 10):
    print("{0} x {1} = {2}".format(dan, i, dan * i))

print("==== all ============")

for i in range(2, 10):
    print("=== {} 단 ===".format(i))
    for j in range(1, 10):
        print("{} X {} = {}".format(i, j, i * j))

print("==== 홀수 ============")
for i in range(11):
    if i % 2 == 0:
        continue
    print(i)
